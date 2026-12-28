"""Local screenshot analysis. No browser, source parsing or network access."""
from __future__ import annotations

import hashlib
from io import BytesIO
import json
import math
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageOps

VIEWS = ("desktop", "mobile")
RUBRIC = ("hierarchy", "type", "spacing", "imagery", "identity")
EXTENSIONS = {"JPEG": "jpg", "PNG": "png", "WEBP": "webp"}


def _smooth_pixels(im, size):
    return np.asarray(im.resize(size, Image.Resampling.LANCZOS), dtype=np.float32) / 255


def _tiles(x, rows, cols):
    return x.reshape(rows, x.shape[0] // rows, cols, x.shape[1] // cols).mean(axis=(1, 3))


def _directional_edges(rgb):
    # Largest channel change preserves boundaries even for equal-luminance colors.
    dx = np.abs(np.diff(rgb, axis=1, prepend=rgb[:, :1])).max(axis=2)
    dy = np.abs(np.diff(rgb, axis=0, prepend=rgb[:1])).max(axis=2)
    return dx, dy


def _unit(x):
    flat = x.ravel()
    norm = np.linalg.norm(flat)
    if norm < 1e-6:
        return np.zeros_like(flat)
    return flat / norm


def _layout(im, rows):
    rgb = _smooth_pixels(im, (384, rows * 24))
    dx, dy = _directional_edges(rgb)
    energy = np.maximum(dx, dy)
    # Fine detail, dominant edge direction, broad surfaces and section changes.
    # Each map gets its own normalization so a high-contrast photo cannot consume
    # the whole score, and a palette reversal keeps the same boundaries.
    area = _tiles(np.clip((energy - .025) * 8, 0, 1), rows, 16)
    vertical = _tiles(dx, rows, 16)
    horizontal = _tiles(dy, rows, 16)
    coarse = _smooth_pixels(im, (16, rows))
    cx, cy = _directional_edges(coarse)
    outline = np.maximum(cx, cy)
    light = coarse.mean(axis=2)
    surfaces = np.abs(light - np.median(light))
    maps = [
        (area, .20), (vertical, .11), (horizontal, .11), (outline, .13),
        (surfaces, .10), (_tiles(area, rows // 2, 4), .10),
        (area.mean(axis=1), .08), (area.mean(axis=0), .05),
        (cy.max(axis=1), .06), (cx.mean(axis=0), .06),
    ]
    return np.concatenate([_unit(layer) * math.sqrt(weight) for layer, weight in maps])


def _colors(im):
    rgb = _smooth_pixels(im, (80, 120))
    cells = np.minimum((rgb * 5).astype(int), 4)
    indices = cells @ np.array([25, 5, 1])
    hist = np.bincount(indices.ravel(), minlength=125)
    return np.sqrt(hist / hist.sum())


def _screen(im, opening):
    """Flag obvious capture and composition risks. Editorial scores are separate."""
    rgb = _smooth_pixels(opening, (320, 320))
    edges = np.maximum(*_directional_edges(rgb))
    detail = float((edges > .07).mean())
    spread = float(np.ptp(np.percentile(rgb.mean(axis=2), [2, 98])))
    page = _smooth_pixels(im, (160, 480))
    busy = np.maximum(*_directional_edges(page))
    bands = (busy > .045).mean(axis=1)
    starts = np.flatnonzero(bands > .015)
    empty_run = np.diff(np.r_[-1, starts, len(bands)]).max() - 1
    blank = float(empty_run / len(bands))
    blocks = _tiles(edges, 8, 8)
    focus = float(blocks.max() / max(.001, float(blocks.mean())))
    flags = []
    score = 100
    if float(busy.max()) < .04:
        flags.append("Page appears blank. Check the capture and loaded assets.")
        score = 0
    else:
        if detail < .012:
            flags.append("The first screen has little visible detail.")
            score -= 40
        if spread < .19:
            flags.append("Narrow opening tonal range. Inspect foreground legibility.")
            score -= 18
        if detail > .45 and focus < 2.5:
            flags.append("Dense detail competes across most of the opening.")
            score -= 15
        if blank > .28:
            flags.append("A long uninterrupted band needs a spacing check.")
            score -= 20
        if min(im.size) < 240:
            flags.append("Small image. Supply a full-resolution capture.")
            score -= 20
    return max(0, score), flags, {
        "opening_edge_fraction": round(detail, 4),
        "opening_tonal_range": round(spread, 4),
        "opening_peak_to_mean": round(focus, 3),
        "longest_flat_band": round(blank, 4),
    }


def _read(path, device, fold):
    blob = path.read_bytes()
    with Image.open(BytesIO(blob)) as src:
        if src.format not in EXTENSIONS or getattr(src, "is_animated", False):
            raise ValueError(f"Expected a still JPEG, WebP or PNG at {path}")
        extension = EXTENSIONS[src.format]
        transposed = ImageOps.exif_transpose(src)
        rgba = transposed.convert("RGBA")
        image = Image.new("RGB", rgba.size, "white")
        image.paste(rgba, mask=rgba.getchannel("A"))
    width, height = image.size
    ratio = 900 / 1440 if device == "desktop" else 844 / 390
    if fold is None:
        fold = round(width * ratio)
    if type(fold) is not int or fold < 1:
        raise ValueError(f"Invalid {device} fold for {path}")
    fold = min(height, fold)
    opening = image.crop((0, 0, width, fold))
    score, flags, metrics = _screen(image, opening)
    sha = hashlib.sha256(blob).hexdigest()
    details = dict(width=width, height=height, fold=fold, flags=flags, metrics=metrics,
                   screen_score=score, sha256=sha, path=path.as_posix())
    feature = {
        "opening": _layout(opening, 12 if device == "desktop" else 24),
        "full": _layout(image, 36 if device == "desktop" else 60),
        "palette": _colors(image),
        "pixels": _smooth_pixels(image, (28, 60)).ravel(),
        "digest": (width, height, hashlib.sha256(image.tobytes()).digest()),
        "extension": extension,
    }
    return details, feature


def _similarities(views):
    # Compare each distinct pair once per viewport. The raw layout score uses
    # non-negative cosine similarities. Distances are bounded independently of
    # which other clients happen to be in the batch.
    mats = {}
    for field in ("opening", "full", "palette"):
        matrix = np.stack([v[field] for v in views])
        mats[field] = np.clip(matrix @ matrix.T, 0, 1)
    result = {}
    for i, first in enumerate(views):
        for j in range(i + 1, len(views)):
            other = views[j]
            exact = first["digest"] == other["digest"]
            opening, full, palette = (float(mats[k][i, j]) for k in ("opening", "full", "palette"))
            layout = .56 * opening + .44 * full
            # Only use the direct pixel comparison to detect near-identical
            # exports. Flat white space by itself must not look like a match.
            error = np.abs(first["pixels"] - other["pixels"]).mean()
            # Don't let a different footer hide a reused opening, or the reverse.
            score = max(.9 * layout + .1 * palette, .93 * max(opening, full))
            if error < .025 and layout > .87:
                score = max(score, 1 - float(error) * 3)
            measures = dict(score=score, opening=opening, full=full, layout=layout, palette=palette)
            result[i, j] = {key: 100.0 if exact else min(99.9, round(value * 100, 1))
                            for key, value in measures.items()}
            result[i, j]["exact"] = exact
    return result


def _manifest(path):
    if path.is_file():
        source = json.loads(path.read_text(encoding="utf-8-sig"))
        return path.parent, source
    sites = []
    for folder in sorted(p for p in path.iterdir() if p.is_dir()):
        site = {"id": folder.name, "name": folder.name}
        for device in VIEWS:
            matches = [p for p in folder.iterdir() if p.stem.lower() == device and
                       p.suffix.lower() in (".png", ".webp", ".jpg", ".jpeg")]
            if len(matches) > 1:
                raise ValueError(f"Multiple {device} captures in {folder}")
            if matches:
                site[device] = matches[0].relative_to(path).as_posix()
        if len(site) > 2:
            sites.append(site)
    return path, {"sites": sites}


def _text(record, key):
    text = record.get(key)
    if not isinstance(text, str) or not text.strip():
        raise ValueError(f"Expected nonempty string: {key}")
    return text.strip()


def _review(report, path, grade_letter):
    notes = json.loads(path.read_text(encoding="utf-8-sig"))
    report["reviewer"] = _text(notes, "reviewer")
    entries = notes["sites"]
    if set(entries) != {site["id"] for site in report["sites"]}:
        raise ValueError("Review IDs must match the screenshot set")
    for site in report["sites"]:
        for device in VIEWS:
            view = site[device]
            note = entries[site["id"]][device]
            if note.get("sha256") != view["sha256"]:
                raise ValueError(f"Stale review for {site['id']} {device}")
            marks = {k: note[k] for k in RUBRIC}
            if any(type(n) is not int or not 1 <= n <= 5 for n in marks.values()):
                raise ValueError("Screenshot rubric marks must be integers from 1 to 5")
            view["review"] = dict(**marks, strength=_text(note, "strength"), fix=_text(note, "fix"))
            view["score"] = sum(marks.values()) * 4
            view["grade"] = grade_letter(view["score"])
    pairs = {frozenset((p["a"], p["b"])): p for p in report["pairs"]}
    for p in notes.get("pairs", []):
        match = pairs.pop(frozenset((p["a"], p["b"])), None)
        if not match or p["verdict"] not in ("revise", "watch", "distinct"):
            raise ValueError(f"Unknown pair, duplicate or invalid verdict for {p['a']} / {p['b']}")
        match["review"] = dict(verdict=p["verdict"], reason=_text(p, "reason"), fix=_text(p, "fix"))


def _rubric(report):
    sites = {}
    for site in report["sites"]:
        sites[site["id"]] = {
            device: dict(sha256=site[device]["sha256"], **dict.fromkeys(RUBRIC), strength="", fix="")
            for device in VIEWS
        }
    return {"reviewer": "", "sites": sites, "pairs": []}


def analyze(target, grade_letter, threshold, review=None):
    base, manifest = _manifest(Path(target))
    if not isinstance(manifest.get("sites"), list) or not manifest["sites"]:
        raise ValueError("Provide a manifest or a directory with paired desktop/mobile captures")
    title = _text(manifest, "title") if "title" in manifest else "Website design review"
    report = dict(title=title, reviewer=None, threshold=threshold, sites=[], pairs=[])
    features = {v: [] for v in VIEWS}
    inputs = {}
    seen = set()
    for entry in manifest["sites"]:
        ident = _text(entry, "id")
        if ident in seen:
            raise ValueError(f"Duplicate site ID {ident}")
        seen.add(ident)
        site = {"id": ident, "name": _text(entry, "name") if "name" in entry else ident}
        for device in VIEWS:
            path = base / _text(entry, device)
            view, feature = _read(path, device, entry.get(device + "_fold"))
            view["path"] = f"images/{view['sha256']}.{feature['extension']}"
            inputs[ident, device] = (path, view["path"])
            view["score"] = view["screen_score"]
            view["grade"] = grade_letter(view["score"])
            site[device] = view
            features[device].append(feature)
        report["sites"].append(site)
    matches = {v: _similarities(features[v]) for v in VIEWS}
    for i, j in matches["desktop"]:
        devices = {v: matches[v][i, j] for v in VIEWS}
        score = max(m["score"] for m in devices.values())
        report["pairs"].append(dict(a=report["sites"][i]["id"], b=report["sites"][j]["id"],
                                    score=score, **devices))
    report["pairs"].sort(key=lambda p: (-p["score"], p["a"], p["b"]))
    # A design may have dozens of close neighbors. Charge at most once per view.
    sites = {s["id"]: s for s in report["sites"]}
    for pair in report["pairs"]:
        for device in VIEWS:
            score = pair[device]["score"]
            for ident, peer in ((pair["a"], pair["b"]), (pair["b"], pair["a"])):
                view = sites[ident][device]
                if "nearest" not in view or score > view["nearest"]["similarity"]:
                    view["nearest"] = {"id": peer, "similarity": score}
    for site in report["sites"]:
        for device in VIEWS:
            view = site[device]
            if "nearest" not in view:
                continue
            near = view["nearest"]
            similarity = near["similarity"]
            if similarity >= threshold:
                label = "Identical rendered pixels" if similarity == 100 else "Compare layout"
                view["flags"].append(f"{label} with {sites[near['id']]['name']}.")
            penalty = 55 if similarity == 100 else 25 if similarity >= 90 else 0
            view["score"] = view["screen_score"] = max(0, view["screen_score"] - penalty)
            view["grade"] = grade_letter(view["score"])
    if review:
        _review(report, Path(review), grade_letter)
    return report, inputs


def markdown(report):
    rows = [f"# {report['title']}", "",
            "Reviewer: " + (report["reviewer"] or "Pixel checks only. No editorial grades."), "",
            "| Site | Desktop | Mobile |", "|---|---:|---:|"]
    for site in report["sites"]:
        marks = [f"{site[k]['grade']} ({site[k]['score']})" for k in VIEWS]
        rows.append(f"| {site['name']} | {marks[0]} | {marks[1]} |")
    rows.extend(["", "## Closest layouts", "",
                 "Higher similarity suggests a closer match. Inspect both screens before changing a page.", ""])
    for pair in report["pairs"][:12]:
        rows.append(f"- {pair['a']} / {pair['b']}: desktop {pair['desktop']['score']}, "
                    f"mobile {pair['mobile']['score']}")
    for pair in report["pairs"]:
        if "review" in pair:
            note = pair["review"]
            rows.extend(["", f"**{pair['a']} / {pair['b']} ({note['verdict']})**",
                         "", note["reason"], "", note["fix"]])
    for site in report["sites"]:
        rows.extend(["", f"## {site['name']}"])
        for device in VIEWS:
            view = site[device]
            rows.extend(["", f"### {device.title()}"])
            if "review" in view:
                rows.extend(["", view["review"]["strength"], "", view["review"]["fix"]])
            rows.extend(["", *(view["flags"] or ["No automated flags."])])
    return "\n".join(rows) + "\n"


def export_html(report, inputs, output):
    template = Path(__file__).with_name("visual_report.html").read_text(encoding="utf-8")
    if template.count("__VISUAL_DATA__") != 1:
        raise ValueError("Missing visual report slot")
    payload = json.dumps(report, separators=(",", ":")).replace("<", "\\u003c")
    for path, relative in inputs.values():
        dest = output.parent / relative
        if dest.parent.is_symlink() or dest.is_symlink():
            raise ValueError(f"Expected an unlinked asset path: {dest}")
        dest.parent.mkdir(exist_ok=True)
        exists = dest.exists()
        content = (dest if exists else path).read_bytes()
        if hashlib.sha256(content).hexdigest() != dest.stem:
            raise ValueError(f"Image changed or destination collision at {dest}")
        if not exists:
            with dest.open("xb") as stream:
                stream.write(content)
    return template.replace("__VISUAL_DATA__", payload)


def run(args, grade_letter):
    threshold = 76 if args.similarity_threshold is None else args.similarity_threshold
    if not 0 <= threshold <= 100:
        raise ValueError("Similarity threshold must be between 0 and 100")
    if args.format == "sarif" or args.chart or args.badge:
        raise ValueError("Visual mode supports Markdown, JSON and offline HTML")
    if args.format == "html" and not (args.out or args.bundle):
        raise ValueError("An HTML report requires --out report.html")
    if args.format == "rubric" and (args.reviews or args.bundle):
        raise ValueError("Create the rubric separately before adding a review")
    target = Path(args.target)
    report, inputs = analyze(target, grade_letter, threshold, args.reviews)
    if args.bundle:
        outputs = {"html": args.bundle / "index.html", "json": args.bundle / "scores.json",
                   "markdown": args.bundle / "review.md"}
    else:
        outputs = {args.format: args.out}
    sources = {source.resolve() for source, _ in inputs.values()} | {target.resolve()}
    if args.reviews:
        sources.add(args.reviews.resolve())
    for output in outputs.values():
        if not output:
            continue
        if output.resolve() in sources:
            raise ValueError("Choose an output path separate from your inputs")
        if output.is_symlink() or (output.exists() and
                                  (not output.is_file() or output.stat().st_nlink > 1)):
            raise ValueError(f"Expected an unlinked report file: {output}")
        output.parent.mkdir(parents=True, exist_ok=True)
    if args.format == "json" and not args.bundle:
        # A JSON-only run writes no assets. Use the original manifest paths.
        base = target if target.is_dir() else target.parent
        for site in report["sites"]:
            for device in VIEWS:
                view = site[device]
                path, _ = inputs[site["id"], device]
                view["path"] = (path.relative_to(base) if path.is_relative_to(base) else path).as_posix()
    render = {"html": lambda: export_html(report, inputs, outputs["html"]),
              "rubric": lambda: json.dumps(_rubric(report), indent=2) + "\n",
              "json": lambda: json.dumps(report, indent=2) + "\n",
              "markdown": lambda: markdown(report)}
    for kind, output in outputs.items():
        text = render[kind]()
        if output:
            output.write_bytes(text.encode("utf-8"))
        else:
            sys.stdout.write(text)
    minimum = min(site[v]["score"] for site in report["sites"] for v in VIEWS)
    return int(minimum < args.min_score)
