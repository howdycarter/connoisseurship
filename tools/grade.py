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
from collections import Counter, defaultdict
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


# --- Scientific scoring methodology (docs/SCORING.md) ---
CATEGORY_WEIGHTS = {"writing":0.20,"ui":0.15,"ux":0.15,"games":0.15,
                    "code":0.15,"content":0.10,"brand":0.10}
SEVERITY_POINTS = {"error":8,"warning":3,"advisory":1}  # multipliers x base 1
GRADE_BANDS = [(90,"A","Serve it"),(80,"B","Good bottle, minor notes"),
               (65,"C","Drinkable, fix the notes"),(50,"D","Corked risk"),
               (0,"F","Pour it out, rebuild")]
CAT_MAP = {"artifact":"brand"}
def _cat(c): return CAT_MAP.get(c,c)
def category_ratings(data, findings):
    applicable=set()
    for f in data["files"]:
        for c in f.get("categories",[]): applicable.add(_cat(c))
    # ux shares ui evidence; brand shares artifact/content evidence
    if "ui" in applicable: applicable.add("ux")
    out={}
    for cat,w in CATEGORY_WEIGHTS.items():
        group=[f for f in findings if _cat(f["category"])==cat or (cat=="ux" and f["category"]=="ui")]
        if cat not in applicable and not group:
            out[cat]={"weight":w,"score":None,"grade":None,"flags":0,
                      "confidence":"not graded","note":"no applicable input"}
            continue
        # per-rule cap: first 3 hits full, then half, prevents one habit dominating
        by_rule=Counter(f["rule_id"] for f in group); deduction=0.0
        seen=Counter()
        for f in group:
            seen[f["rule_id"]]+=1
            deduction+=SEVERITY_POINTS[f["severity"]]*(1 if seen[f["rule_id"]]<=3 else 0.5)
        distinct=len(by_rule)
        cluster=max(0,distinct-2)*2  # cluster penalty: 3+ distinct rules
        score=max(0,round(100-deduction-cluster))
        conf="high" if len(data["files"])>=3 else "medium" if group else "low"
        out[cat]={"weight":w,"score":score,"grade":grade_letter(score),
                  "flags":len(group),"distinct_rules":distinct,
                  "cluster_penalty":cluster,"confidence":conf}
    return out
def top_moves(findings, limit=5):
    groups=defaultdict(list)
    for f in findings: groups[(f["rule_id"],f["title"])].append(f)
    moves=[]
    for (rid,title),g in groups.items():
        gain=sum(SEVERITY_POINTS[f["severity"]] for f in g[:3]) +              sum(SEVERITY_POINTS[f["severity"]]*0.5 for f in g[3:])
        effort="S (<30 min)" if len(g)<=2 else "M (half day)" if len(g)<=8 else "L (1+ day)"
        moves.append({"rule_id":rid,"title":title,"severity":g[0]["severity"],
          "count":len(g),"score_gain_estimate":round(gain,1),"effort":effort,
          "locations":[f"{f['path']}:{f['line']}" for f in g[:10]],
          "before":g[0]["excerpt"].strip()[:200],"after":g[0]["fix"],
          "priority":round(gain/{"S":1,"M":3,"L":8}[effort[0]],2)})
    return sorted(moves,key=lambda m:-m["priority"])[:limit]
def render_svg(r):
    cats=[(k,v) for k,v in r["categories"].items() if v["score"] is not None]
    h=70+len(cats)*34
    rows=[]
    for i,(k,v) in enumerate(cats):
        y=58+i*34; w=int(v["score"]*3.4)
        color="#722F37" if v["score"]<65 else "#B9975B" if v["score"]<90 else "#2E5E3A"
        rows.append(f'<text x="20" y="{y+15}" font-family="Georgia" font-size="14">{k}</text>'
          f'<rect x="110" y="{y}" width="340" height="18" fill="#EEE6D6"/>'
          f'<rect x="110" y="{y}" width="{w}" height="18" fill="{color}"/>'
          f'<text x="460" y="{y+15}" font-family="Georgia" font-size="14">{v["score"]} {v["grade"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="560" height="%d">'
      '<rect width="100%%" height="100%%" fill="#FBF6EA"/>'
      '<text x="20" y="32" font-family="Georgia" font-size="20">Connoisseurship %s %d/100</text>%s</svg>'
      % (h,r["grade"],r["score"],"".join(rows)))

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
    findings=[x for file in data["files"] for x in file["findings"]]
    counts=Counter(f["severity"] for f in findings)
    score=int(data["overall_score"])
    cats=category_ratings(data,findings)
    graded=[v for v in cats.values() if v["score"] is not None]
    confidence="high" if len(data["files"])>=5 else "medium" if len(data["files"])>=2 else "low (single input)"
    return {"brand":"Connoisseurship grading","taste_rules":"Chris Carter",
      "target":target,"vintage":str(date.today().year),"score":score,
      "grade":grade_letter(score),
      "grade_band":next(label for floor,letter,label in GRADE_BANDS if score>=floor),
      "confidence":confidence,
      "methodology":{"category_weights":CATEGORY_WEIGHTS,
        "severity_points":SEVERITY_POINTS,
        "cluster_penalty":"2 points per distinct rule beyond 2, per category",
        "per_rule_cap":"first 3 hits full points, later hits half",
        "grade_bands":[{"min":f,"grade":g,"meaning":m} for f,g,m in GRADE_BANDS]},
      "categories":cats,"top_5_moves":top_moves(findings),
      "flags":{s:counts.get(s,0) for s in SEVERITIES},
      "flags_total":len(findings),"files_graded":len(data["files"]),
      "files":data["files"]}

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
    lines += [f"| Confidence | {r['confidence']} |",
              f"| Band | {r['grade_band']} |", "",
              "## Score chart", "",
              "```",]
    for cat,v in r["categories"].items():
        if v["score"] is None:
            lines.append(f"{cat:8} not graded")
        else:
            bar="#"*int(v["score"]/5)+"-"*(20-int(v["score"]/5))
            lines.append(f"{cat:8} {bar} {v['score']:3} {v['grade']}  weight {int(v['weight']*100)}%  flags {v['flags']}")
    lines += ["```", "", "## Top 5 moves", ""]
    if not r["top_5_moves"]:
        lines += ["No moves. Clean pour.", ""]
    for i,m in enumerate(r["top_5_moves"],1):
        lines += [f"### {i}. {m['rule_id']} {m['title']} ({m['severity']}, x{m['count']})",
          f"- Score gain if fixed: +{m['score_gain_estimate']} estimated",
          f"- Effort: {m['effort']}",
          f"- Locations: {', '.join('`'+x+'`' for x in m['locations'])}",
          f"- Before: {m['before']}",
          f"- After: {m['after']}", ""]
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
    ap.add_argument("--chart", help="write SVG score chart here")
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
            if tmp:  # relabel before summarizing so top moves carry the URL
                for file in data["files"]:
                    file["path"] = args.target
                    for f in file["findings"]:
                        f["path"] = args.target
            report = summarize(data, args.target)
            out = render_markdown(report) if args.format == "markdown" \
                else json.dumps(report, indent=2)
        report = summarize(data, args.target)
        if args.chart:
            with open(args.chart,"w",encoding="utf-8") as fh: fh.write(render_svg(report))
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
