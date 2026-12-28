#!/usr/bin/env python3
"""Grade a source snapshot or compare a collection of local screenshots."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from http.client import HTTPException
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
import urllib.request

if __package__:
    from . import slopgate as engine
else:
    import slopgate as engine

BANDS = {"A": "Serve it", "B": "Minor notes", "C": "Review the notes",
         "D": "Rework the draft", "F": "Revisit the direction"}
SEVERITIES = ("error", "warning", "advisory")
CATEGORIES = tuple(dict.fromkeys(rule.category for rule in engine.RULES))
MAX_URL_BYTES = 2_000_000
BUNDLE = {"json": "connoisseurship-report.json", "markdown": "connoisseurship-report.md",
          "sarif": "connoisseurship.sarif", "badge": "connoisseurship-badge.json",
          "chart": "score-chart.svg"}


def fetch_url(url):
    """Keep source lines and markup so the same static checks run on files and URLs."""
    parts = urlsplit(url)
    if not parts.hostname or parts.username is not None or parts.password is not None:
        raise ValueError("use a public HTTP(S) URL without credentials")
    request = urllib.request.Request(url, headers={"User-Agent": "connoisseurship/" + engine.VERSION})
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read(MAX_URL_BYTES + 1)
        mime = response.headers.get_content_type() if hasattr(response, "headers") else ""
    if len(raw) > MAX_URL_BYTES:
        raise ValueError("URL response exceeds 2 MB, save it locally for review")
    if b"\x00" in raw:
        raise ValueError("expected text at URL")
    text = raw.decode("utf-8-sig")
    ext = Path(parts.path).suffix.lower()
    if mime in ("text/html", "application/xhtml+xml") or re.search(
            r"(?i)<!doctype\s+html|<html\b|<body\b", text[:5000]):
        ext = ".html"
    return text, ext or ".txt"


def category_ratings(results):
    """Describe each group only where those rules ran. No UI to UX extrapolation."""
    ratings = {}
    for category in CATEGORIES:
        scores = []
        flags = 0
        for result in results:
            if category not in result.categories:
                continue
            findings = [f for f in result.findings
                        if f.category == category and f.rule_id != "A005"]
            flags += len(findings)
            scores.append(engine.score_findings(findings))
        value = round(sum(scores) / len(scores)) if scores else None
        ratings[category] = {"files": len(scores), "score": value, "flags": flags,
                             "grade": engine.grade_letter(value) if scores else None}
    return ratings


def top_moves(results, score, limit=5):
    """Simulate removing a whole rule, including caps and any lost cluster."""
    groups = defaultdict(list)
    for result in results:
        for finding in result.findings:
            if finding.rule_id != "A005":
                groups[finding.rule_id].append(finding)
    moves = []
    for rid, group in groups.items():
        first = group[0]
        gain = engine.overall_score(results, omit_rule=rid) - score
        moves.append({
            "rule_id": rid, "title": first.title,
            "severity": min((f.severity for f in group), key=SEVERITIES.index),
            "count": len(group), "score_gain_estimate": gain,
            "locations": [f"{f.path}:{f.line}" for f in group[:10]],
            "before": first.excerpt.strip()[:200], "after": first.fix,
        })
    return sorted(moves, key=lambda m: (-m["score_gain_estimate"],
                                       SEVERITIES.index(m["severity"]), m["rule_id"]))[:limit]


def summarize(results, target):
    score = engine.overall_score(results)
    letter = engine.grade_letter(score)
    counts = Counter(f.severity for r in results for f in r.findings)
    categories = category_ratings(results)
    return {
        "brand": "Connoisseurship grading", "engine": engine.VERSION,
        "target": target, "score": score, "grade": letter, "grade_band": BANDS[letter],
        "scope": ("Static response only. Scripts were not run. Check rendered content separately."
                  if re.match(r"^https?://", target, re.I)
                  else "Local source. Scores reflect only the checks listed here."),
        "profiles": sorted({r.profile for r in results}),
        "methodology": {
            "overall": "Rounded mean of capped per-file scores",
            "rule_deduction": "weight * min(occurrences, cap)",
            "cluster": "A005 applies once at five distinct rules in a file",
            "categories": "Applicable files only, excluding the file-wide cluster",
            "gain": "Rescore with one rule omitted, including any lost cluster",
        },
        "categories": categories,
        "top_5_moves": top_moves(results, score),
        "flags": {s: counts[s] for s in SEVERITIES},
        "flags_total": sum(counts.values()), "files_graded": len(results),
        "files": [{"path": r.path, "profile": r.profile, "score": r.score,
                   "grade": r.grade, "categories": list(r.categories), "metrics": r.metrics,
                   "suppressed": r.suppressed, "findings": [f.as_dict() for f in r.findings]}
                  for r in results],
    }


def literal(value):
    """Keep file names and excerpts inert in a Markdown table or job summary."""
    text = " ".join(str(value).split()).replace("|", r"\|")
    fence = "`" * (1 + max((len(t) for t in re.findall(r"`+", text)), default=0))
    return f"{fence} {text} {fence}" if text else "(empty)"


def render_markdown(report):
    r = report
    active = [c for c, v in r["categories"].items() if v["files"]]
    skipped = [c for c, v in r["categories"].items() if not v["files"]]
    lines = [
        "# Connoisseurship", "",
        "| Wine label | Result |", "|---|---|",
        f"| Target | {literal(r['target'])} |",
        f"| Score | **{r['score']}/100** |",
        f"| Grade | **{r['grade']}** |",
        f"| Files graded | {r['files_graded']} |",
        f"| Profiles | {literal(', '.join(r['profiles']))} |",
        f"| Checked | {', '.join(active) or 'none'} |",
        f"| Skipped | {', '.join(skipped) or 'none'} |",
        f"| Flags | {r['flags_total']} total ({r['flags']['error']} errors, "
        f"{r['flags']['warning']} warnings, {r['flags']['advisory']} advisories) |", "",
        "## Coverage", "", r["scope"], "",
        "Each row covers the files checked for that category. The overall grade uses each "
        "file once and includes the cluster deduction.", "",
        "| Category | Files | Score | Flags |", "|---|---:|---:|---:|",
    ]
    for name in active:
        cat = r["categories"][name]
        lines.append(f"| {name} | {cat['files']} | {cat['score']} | {cat['flags']} |")
    if not r["flags_total"]:
        lines += ["", "No matches under the selected rules. Check the facts and try the swap test."]
    if r["top_5_moves"]:
        lines += ["", "## What to review first", "",
                  "Each estimate removes one rule across the same files. Estimates can overlap.", ""]
        for move in r["top_5_moves"]:
            lines += [f"### {move['rule_id']} {move['title']}", "",
                      f"Estimated change **+{move['score_gain_estimate']}** "
                      f"across {move['count']} matches.", "",
                      f"Example {literal(move['locations'][0])} {literal(move['before'])}", "",
                      move["after"], ""]
    for severity in SEVERITIES:
        if not r["flags"][severity]:
            continue
        lines += ["", f"## {severity.capitalize()} ({r['flags'][severity]})", ""]
        for file in r["files"]:
            for finding in file["findings"]:
                if finding["severity"] == severity:
                    loc = f"{finding['path']}:{finding['line']}:{finding['column']}"
                    lines += [f"- **{finding['rule_id']}** {literal(loc)} "
                              f"{literal(finding['excerpt'])} {finding['fix']}"]
    return "\n".join(lines).rstrip() + "\n"


def render_svg(report):
    cats = [(k, v) for k, v in report["categories"].items() if v["files"]]
    height = 76 + 34 * len(cats)
    title = f"Connoisseurship {report['grade']} {report['score']}/100"
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="560" height="{height}" '
        f'viewBox="0 0 560 {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{title}</title>',
        '<desc id="desc">Scores for checked categories only. '
        + ", ".join(f"{k} {v['score']}" for k, v in cats) + '.</desc>',
        '<rect width="100%" height="100%" fill="#18130f"/>',
        '<g font-family="Georgia, serif" fill="#fff3d9">',
        f'<text x="20" y="34" font-size="20">{title}</text>',
    ]
    for i, (name, cat) in enumerate(cats):
        y = 58 + i * 34
        svg += [f'<text x="20" y="{y+14}">{name}</text>',
                f'<rect x="110" y="{y}" width="340" height="16" fill="#564432"/>',
                f'<rect x="110" y="{y}" width="{cat["score"]*3.4:.1f}" height="16" fill="#f6b760"/>',
                f'<text x="465" y="{y+14}">{cat["score"]} {cat["grade"]}</text>']
    return "\n".join(svg + ["</g>", "</svg>", ""])


def badge(report, label="connoisseurship"):
    color = {"A": "brightgreen", "B": "green", "C": "yellow",
             "D": "orange", "F": "red"}[report["grade"]]
    return {"schemaVersion": 1, "label": label, "color": color,
            "message": f"{report['grade']} {report['score']}/100"}



def encode(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main(argv=None):
    cli = argparse.ArgumentParser(description="Grade a local target or a public HTTP(S) URL.")
    cli.add_argument("target", help="file, directory, - for stdin or public URL")
    cli.add_argument("--profile", default="auto", help="auto, built-in or project profile")
    cli.add_argument("--config", help="project configuration, default .slopgate.json")
    cli.add_argument("--visual", action="store_true", help="compare paired desktop and mobile screenshots")
    cli.add_argument("--reviews", type=Path, help="screenshot grades with reviewer notes and image hashes")
    cli.add_argument("--similarity-threshold", type=float, help="visual review threshold, default 76")
    cli.add_argument("--format", choices=("markdown", "json", "sarif", "html", "rubric"), default="markdown")
    cli.add_argument("--out", type=Path, help="write the requested format here")
    cli.add_argument("--chart", type=Path, help="write a category chart as SVG")
    cli.add_argument("--badge", type=Path, help="write badge JSON")
    cli.add_argument("--bundle", type=Path, help="write all reports for this mode to a directory")
    cli.add_argument("--min-score", type=int, default=80, help="0 for advisory, default 80")
    args = cli.parse_args(argv)
    if not 0 <= args.min_score <= 100:
        cli.error("--min-score must be between 0 and 100")
    if args.bundle and (args.out or args.chart or args.badge):
        cli.error("--bundle replaces --out, --chart and --badge")
    if args.visual:
        if args.config or args.profile != "auto" or args.target == "-" or re.match(r"^https?://", args.target, re.I):
            cli.error("visual mode uses a local screenshot folder or manifest without source profiles")
        try:
            if __package__:
                from . import visual
            else:
                import visual
        except ImportError as exc:
            cli.error(f"Install visual dependencies with pip install -r tools/requirements-visual.txt ({exc})")
        try:
            return visual.run(args, engine.grade_letter)
        except (ValueError, OSError, KeyError, TypeError, AttributeError, RuntimeError) as exc:
            cli.error(str(exc))
    if args.format in ("html", "rubric") or args.reviews or args.similarity_threshold is not None:
        cli.error("visual report options require --visual")

    try:
        outputs = {fmt: args.bundle / name for fmt, name in BUNDLE.items()} if args.bundle else {
            fmt: dest for fmt, dest in [(args.format, args.out), ("badge", args.badge),
                                         ("chart", args.chart)] if dest is not None}
        paths = list(outputs.values())
        if len({p.resolve() for p in paths}) != len(paths):
            raise ValueError("each report requires a distinct path")
        for path in paths:
            if path.is_symlink() or (path.exists() and
                                     (not path.is_file() or path.stat().st_nlink > 1)):
                raise ValueError(f"expected an unlinked report file: {path}")
        config = engine.load_config(args.config)
        if re.match(r"^https?://", args.target, re.I):
            text, extension = fetch_url(args.target)
            results = [engine.scan_document(args.target, text, args.profile, config, extension)]
        else:
            if any(p.resolve() == Path(args.target).resolve() for p in paths):
                raise ValueError("a report would overwrite its input")
            results = engine.scan_paths([args.target], args.profile, config, exclude_paths=paths)
        report = summarize(results, args.target)
        formats = {
            "json": lambda: encode(report),
            "markdown": lambda: render_markdown(report),
            "sarif": lambda: engine.render_sarif(results) + "\n",
            "chart": lambda: render_svg(report),
            "badge": lambda: encode(badge(report)),
        }
        if args.bundle:
            args.bundle.mkdir(parents=True, exist_ok=True)
        for kind, path in outputs.items():
            path.write_bytes(formats[kind]().encode("utf-8"))
        if not args.out and not args.bundle:
            sys.stdout.write(formats[args.format]())
        return 0 if report["score"] >= args.min_score else 1
    except (OSError, ValueError, RuntimeError, HTTPException) as exc:
        sys.stderr.write(f"grade: {exc}\n")
        return 2


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    raise SystemExit(main())
