#!/usr/bin/env python3
"""Index the checked-in research notes without fetching or validating remote posts."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

CORPUS = Path(__file__).resolve().parents[1] / "corpus"

# Keep scheme-less status links. Do not turn bare IDs, handle mentions, or
# the example placeholder in batch2-brand.md into URLs.
URL = re.compile(
    r"(?<![\w./])(?:https?://[^\s<>\x60]+|(?:www\.)?(?:x|twitter)\.com/\w+/status/\d+\b)",
    re.I,
)
STATUS = re.compile(r"(?:https?://)?(?:www\.)?(?:x|twitter)\.com/\w+/status/(\d+)(?!\w)", re.I)
GRADE = re.compile(
    r"\bgrade:\s*([ABC]\b|snippet-grade|page-embedded(?: \([^)]+\))?)|\|\s*([ABC])\s*$",
    re.I,
)
# The same letter can measure relevance, source quality, or URL format.
# Only these notes use C specifically for thin or link-only evidence.
THIN_C = {
    "batch2-general.md", "batch2-video-music.md", "batch2-writing.md",
    "batch3-brand-general.md", "batch3-newtopics.md", "batch3-ui-video.md",
}
SECONDARY = {
    "batch2-code.md", "batch2-content.md", "batch2-general.md",
    "batch2-writing.md", "batch3-brand-general.md", "batch3-newtopics.md",
    "x-writing-content-code.md",
}
REPORTED = {
    "batch2-brand.md", "batch2-games.md", "batch2-ui.md", "batch2-ux-design.md",
    "batch2-video-music.md", "batch3-ui-video.md", "x-games.md", "x-ui-ux-design.md",
}


def evidence(name, line, grade):
    """Use only the method and labels recorded in the collection notes."""
    if name == "batch3-computeruse.md":
        if "[CU]" in line or line.rstrip().endswith("| CU"):
            return "screen_capture"
        if "[search]" in line:
            return "snippet_reported"
    if name == "x-initial.md":
        return "screen_capture"  # See README-100.md, line 2.
    if grade == "C" and name in THIN_C:
        return "url_only"
    if name == "batch2-ux-design.md" and (grade or "").startswith("page-embedded"):
        return "secondary"
    if name in SECONDARY:
        return "secondary"
    if name in REPORTED:
        return "snippet_reported"
    return "url_only"


def raw_grade(lines, idx):
    line = lines[idx]
    # In the two multiline formats the grade follows the URL. A blank
    # line or new heading bounds the record so its neighbor cannot leak in.
    if line.startswith("- URL:"):
        for following in lines[idx + 1:idx + 4]:
            if not following.strip() or following.startswith(("#", "- URL:")):
                break
            line += " " + following
    match = GRADE.search(line)
    return (match[1] or match[2]) if match else None


def inventory(folder):
    statuses = defaultdict(list)
    references = defaultdict(list)
    files = {}
    methods = Counter()
    for path in sorted(folder.rglob("*.md"), key=lambda p: p.as_posix()):
        if path == folder / "README.md":
            continue
        name = path.relative_to(folder).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        counts = {"status_mentions": 0, "other_mentions": 0}
        for idx, line in enumerate(lines):
            for hit in URL.finditer(line):
                url = hit.group().rstrip(".,;:!?)]}")
                record = {"file": "corpus/" + name, "line": idx + 1}
                status = STATUS.match(url)
                if status:
                    grade = raw_grade(lines, idx)
                    kind = evidence(name, line, grade)
                    methods[kind] += 1
                    statuses[status[1]].append({
                        **record, "url": status[0], "raw_grade": grade, "evidence": kind,
                    })
                    counts["status_mentions"] += 1
                elif not url.lower().endswith("/status/"):
                    references[url].append({**record, "evidence": "url_only"})
                    counts["other_mentions"] += 1
        files[name] = counts
    return {
        "schema_version": 1,
        "counts": {
            "source_files": len(files),
            "status_mentions": sum(methods.values()),
            "unique_status_ids": len(statuses),
            "status_mentions_by_evidence": dict(sorted(methods.items())),
            "other_mentions": sum(map(len, references.values())),
            "unique_other_urls": len(references),
        },
        "source_files": files,
        "statuses": dict(sorted(statuses.items())),
        "other_urls": dict(sorted(references.items())),
    }


def readme(registry):
    counts = registry["counts"]
    methods = counts["status_mentions_by_evidence"]
    rows = "\n".join(
        f"| [{name}]({name}) | {n['status_mentions']} | {n['other_mentions']} |"
        for name, n in registry["source_files"].items()
    )
    return f"""# Corpus source registry

The [registry](registry.json) lists **{counts['status_mentions']:,} status links** from X or Twitter
pointing to **{counts['unique_status_ids']:,} distinct IDs**. The {counts['source_files']} research notes also cite
{counts['unique_other_urls']} other distinct web URLs. This offline inventory cannot confirm that a post is
still available or that a paraphrase is accurate.

## Read the evidence

The table counts occurrences. A repeated ID can have different evidence in each note.

| Recorded evidence | Status links | What the note supports |
| --- | ---: | --- |
| `screen_capture` | {methods.get('screen_capture', 0)} | The collector marked a screen capture or recorded it in the [initial sweep](README-100.md). A feed view can omit context. |
| `secondary` | {methods.get('secondary', 0)} | A digest, article or other intermediary supplied a link and context. The collector may have seen only an excerpt. |
| `snippet_reported` | {methods.get('snippet_reported', 0)} | Search results, snippets or a mix of snippets and pages with no stronger per-entry attribution. |
| `url_only` | {methods.get('url_only', 0)} | A link with thin or unspecified evidence. New files start here until their method is mapped. |

No entry carries a claim of independent review of the original post. Open the
original and check the claim in context before quoting it or relying on a number.
Rights in the original posts remain with their authors.

Look up an ID as a string in `statuses`. Each occurrence points to a repository file
and a one-based line. The recorded URL stops at the ID, omitting sharing parameters.
The links without a scheme stay that way. Bare IDs, templates and the generated
README do not count. `other_urls` groups full HTTP(S) links by literal URL.

`raw_grade` preserves a source label when present. Read it alongside the note’s key.
Grade A in [brand](batch2-brand.md#L4) describes URL format, in
[writing](batch2-writing.md#L5) a reproduction by a secondary source, and in
[code](batch2-code.md#L7) relevance to the topic. None certifies a claim.

## Source notes

Earlier counts describe individual collection runs. Use the current totals above
when citing the full inventory.

| File | Status links | Other links |
| --- | ---: | ---: |
{rows}

## Maintenance

Run these commands from the repository root after editing source notes.

```sh
python tools/build_corpus.py
python tools/build_corpus.py --check
```

The first command rebuilds this page and the registry. The second reads both
without writing and exits with code 1 if either is stale.
"""


def main(argv=None, folder=CORPUS):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail on missing or stale output")
    args = parser.parse_args(argv)
    registry = inventory(folder)
    targets = {
        "registry.json": json.dumps(registry, ensure_ascii=False, indent=2) + "\n",
        "README.md": readme(registry),
    }
    stale = []
    for filename, expected in targets.items():
        path = folder / filename
        if path.is_file() and path.read_text(encoding="utf-8") == expected:
            continue
        if args.check:
            stale.append(filename)
        else:
            path.write_bytes(expected.encode("utf-8"))
    if stale:
        sys.stderr.write("Stale corpus files: " + ", ".join(stale) + ". Run python tools/build_corpus.py\n")
        return 1
    counts = registry["counts"]
    sys.stdout.write(f"{counts['status_mentions']} links, {counts['unique_status_ids']} distinct status IDs\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
