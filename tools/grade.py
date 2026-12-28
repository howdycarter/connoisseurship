#!/usr/bin/env python3
"""Connoisseurship grading: Chris Carter taste rules, wine-label report.

Grades a file, directory, repo path, or URL. Engine: slopgate.py beside
this file (76 rules). This layer is the brand: score /100, grade A-F,
flags by severity (error, warning, advisory), a fix for every flag,
and a wine-label markdown report. No website. Results generate
themselves: CLI locally, GitHub Action in CI, PR comment, badge.

Usage:
  python3 tools/grade.py <path-or-url> [--format markdown|json|sarif]
                         [--out FILE] [--badge FILE] [--min-score 80]
Exit: 0 pass, 1 below min-score, 2 usage/IO error.
"""
from __future__ import annotations
import argparse, html, json, os, re, subprocess, sys, tempfile
import urllib.request
from collections import Counter
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "slopgate.py")
SEVERITIES = ("error", "warning", "advisory")
TASTING = {  # Chris taste rules, in his register
    "error": "Corked. Fix before it ships.",
    "warning": "Off note. A connoisseur catches it.",
    "advisory": "Finish. Polish, not rescue.",
}

def grade_letter(score: int) -> str:
    return "A" if score >= 90 else "B" if score >= 80 else \
           "C" if score >= 65 else "D" if score >= 50 else "F"

def fetch_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "connoisseurship-grade/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read(2_000_000).decode("utf-8", "replace")
    if "<html" in raw[:2000].lower() or "<body" in raw[:5000].lower():
        raw = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", raw)
        raw = re.sub(r"(?i)</(p|div|li|h[1-6]|tr|section|article)>", "\n", raw)
        raw = re.sub(r"(?s)<[^>]+>", " ", raw)
        raw = html.unescape(raw)
        raw = "\n".join(re.sub(r"[ \t]+", " ", ln).strip() for ln in raw.splitlines())
        raw = re.sub(r"\n{3,}", "\n\n", raw)
    return raw

def run_engine(paths):
    p = subprocess.run([sys.executable, ENGINE, "--format", "json",
                        "--fail-on", "never", "--min-score", "0", *paths],
                       capture_output=True, text=True)
    if p.returncode not in (0, 1) or not p.stdout.strip():
        raise RuntimeError(p.stderr.strip() or "slopgate engine failed")
    return json.loads(p.stdout)

def summarize(data, target):
    findings = [f for f in
                (x for file in data["files"] for x in file["findings"])]
    counts = Counter(f["severity"] for f in findings)
    score = int(data["overall_score"])
    return {
        "brand": "Connoisseurship grading",
        "taste_rules": "Chris Carter",
        "target": target,
        "vintage": str(date.today().year),
        "score": score, "grade": grade_letter(score),
        "flags": {s: counts.get(s, 0) for s in SEVERITIES},
        "flags_total": len(findings),
        "files_graded": len(data["files"]),
        "files": data["files"],
    }

def render_markdown(r):
    lines = [
        "# Connoisseurship",
        "",
        "## Removing AI slop, graded by taste",
        "",
        "| Wine label | |",
        "|---|---|",
        f"| Vintage | {r['vintage']} |",
        f"| Target | `{r['target']}` |",
        f"| Score | **{r['score']}/100** |",
        f"| Grade | **{r['grade']}** |",
        f"| Files graded | {r['files_graded']} |",
        f"| Flags | {r['flags_total']} total: "
        f"{r['flags']['error']} error, {r['flags']['warning']} warning, "
        f"{r['flags']['advisory']} advisory |",
        "",
    ]
    findings = [f for file in r["files"] for f in file["findings"]]
    if not findings:
        lines += ["Clean pour. No flags. Ship it.", ""]
    for sev in SEVERITIES:
        group = [f for f in findings if f["severity"] == sev]
        if not group:
            continue
        lines += [f"## {sev.capitalize()} ({len(group)})",
                  f"*{TASTING[sev]}*", ""]
        for f in group:
            lines += [
                f"- **{f['rule_id']} {f['title']}** "
                f"`{f['path']}:{f['line']}`",
                f"  - Flag: {f['excerpt'].strip()[:160]}",
                f"  - Fix: {f['fix']}",
            ]
        lines.append("")
    lines += ["---",
              "Connoisseurship grading. Chris Carter taste rules. "
              "One tell proves nothing. A cluster is the finding.", ""]
    return "\n".join(lines)

def render_sarif(r):
    # Re-run engine in SARIF for exact rule metadata.
    return None  # handled in main via engine pass-through

def badge(r):
    color = {"A": "brightgreen", "B": "green", "C": "yellow",
             "D": "orange", "F": "red"}[r["grade"]]
    return {"schemaVersion": 1, "label": "connoisseurship",
            "message": f"{r['grade']} {r['score']}/100", "color": color}

def main(argv=None):
    ap = argparse.ArgumentParser(prog="connoisseurship-grade",
        description="Connoisseurship grading: file, directory, repo, or URL.")
    ap.add_argument("target", help="file, directory, repo path, or http(s) URL")
    ap.add_argument("--format", choices=("markdown", "json", "sarif"),
                    default="markdown")
    ap.add_argument("--out", help="write report to file instead of stdout")
    ap.add_argument("--badge", help="write shields.io endpoint badge JSON here")
    ap.add_argument("--min-score", type=int, default=80)
    args = ap.parse_args(argv)

    tmp = None
    try:
        if re.match(r"https?://", args.target):
            text = fetch_url(args.target)
            suffix = ".md" if args.target.endswith((".md", ".txt")) else ".html.txt"
            fd, tmp = tempfile.mkstemp(suffix=suffix, prefix="connoisseurship-")
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write(text)
            paths = [tmp]
        elif os.path.exists(args.target):
            paths = [args.target]
        else:
            print(f"error: no such path or URL: {args.target}", file=sys.stderr)
            return 2

        if args.format == "sarif":
            p = subprocess.run([sys.executable, ENGINE, "--format", "sarif",
                                "--fail-on", "never", "--min-score", "0", *paths],
                               capture_output=True, text=True)
            out = p.stdout
            data = run_engine(paths)
        else:
            data = run_engine(paths)
            report = summarize(data, args.target)
            # URL temp path leaks into findings; relabel to the URL.
            if tmp:
                for file in report["files"]:
                    file["path"] = args.target
                    for f in file["findings"]:
                        f["path"] = args.target
            out = render_markdown(report) if args.format == "markdown" \
                else json.dumps(report, indent=2)
        report = summarize(data, args.target)
        if args.badge:
            with open(args.badge, "w", encoding="utf-8") as fh:
                json.dump(badge(report), fh, indent=2)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as fh:
                fh.write(out if out.endswith("\n") else out + "\n")
        else:
            print(out)
        return 0 if report["score"] >= args.min_score else 1
    except Exception as e:  # IO, network, engine
        print(f"error: {e}", file=sys.stderr)
        return 2
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)

if __name__ == "__main__":
    raise SystemExit(main())
