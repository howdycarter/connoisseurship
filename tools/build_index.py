"""Build the agent map and reading list from the live registry and local notes."""
import argparse
import json
from pathlib import Path
import sys

if __package__:
    from . import slopgate
else:
    import slopgate

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {
    "writing": "prose, email, scripts and documentation",
    "content": "articles, marketing and social posts",
    "brand": "identity, naming and proof",
    "games": "gameplay, HUD, dialogue, levels and store pages",
    "design": "typography, color, composition and motion",
    "ui": "components, icons, states and dashboards",
    "ux": "flows, friction, errors and task order",
    "code": "diffs, tests, comments and abstractions",
    "labs": "building or evaluating a skill",
    "foundations": "reason behind a design rule",
}
GUIDES = {
    "Skill installation": "docs/INSTALL.md", "Profiles and exceptions": "docs/PROFILES.md",
    "Grading": "docs/GRADING.md", "Scoring": "docs/SCORING.md",
    "GitHub Action": "docs/ACTION.md", "Annotation gallery": "examples/README.md",
    "Offline guide": "docs/index.html", "Benchmark": "docs/BENCHMARK.md",
    "Pilot results": "evals/pilot/README.md", "Source inventory": "corpus/README.md",
    "Reverse engineering notes": "tools/REVERSE-ENGINEERING.md",
}


def build():
    chapters = []
    for path in sorted((ROOT / "chapters").glob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        chapters.append({
            "id": path.stem, "path": path.relative_to(ROOT).as_posix(),
            "title": lines[0].removeprefix("# "), "lines": len(lines),
            "sections": [line[3:] for line in lines if line.startswith("## ")],
        })
    if {c["id"] for c in chapters} != set(ROUTES):
        raise ValueError("Update the routing map for the current chapters")
    rules = [{"id": r.id, "name": r.title, "category": r.category, "severity": r.severity,
              "weight": r.weight, "cap": r.cap, "fix": r.fix, "source": r.source}
             for r in slopgate.RULES]
    registry = json.loads((ROOT / "corpus/registry.json").read_text(encoding="utf-8"))
    entry = {"agents": "AGENTS.md", "llms": "llms.txt", "skill": "SKILL.md",
             "readme": "README.md", "index": "index.json"}
    tools = [
        {"id": "slopgate", "path": "tools/slopgate.py", "rules": len(rules),
         "profiles": ["auto", *slopgate.PROFILES],
         "commands": ["python tools/slopgate.py README.md",
                      "python tools/slopgate.py --profile games tools/tests/fixtures/slop-game.md",
                      "python tools/slopgate.py --list-rules --format json"],
         "outputs": ["text", "json", "sarif"], "exit_codes": {"0": "pass", "1": "fail", "2": "error"}},
        {"id": "grade", "path": "tools/grade.py",
         "commands": ["python tools/grade.py README.md --bundle ../review"],
         "outputs": ["markdown", "json", "sarif", "badge", "chart"]},
        {"id": "visual-grading", "path": "tools/grade.py", "guide": "docs/VISUAL.md",
         "dependencies": "tools/requirements-visual.txt",
         "commands": ["python tools/grade.py captures --visual --bundle review --min-score 0",
                      "python tools/grade.py captures --visual --format rubric --out notes.json"],
         "outputs": ["html", "markdown", "json", "rubric"]},
        {"id": "action", "path": "action.yml", "advisory_by_default": True},
        {"id": "install", "path": "tools/install_skill.py"},
        {"id": "benchmark", "path": "tools/benchmark.py"},
    ]
    index = {
        "name": "connoisseurship", "title": "Connoisseurship", "version": slopgate.VERSION,
        "license": "MIT", "visibility": "public", "repo": "https://github.com/howdycarter/connoisseurship",
        "entrypoints": entry, "guides": GUIDES,
        "how_to_use": ["Read AGENTS.md and SKILL.md", "Choose one or two chapters",
                       "Select a profile and scan", "Review the decisions and compare revisions"],
        "tests": ["swap", "deletion", "specificity", "cluster"], "visual_check": "squint",
        "routing": ROUTES, "chapters": chapters, "tools": tools, "rules": rules,
        "corpus": {"files": ["corpus/" + name for name in registry["source_files"]],
                   "registry": "corpus/registry.json", "readme": "corpus/README.md",
                   "counts": registry["counts"], "note": "URL inventory only. Check evidence by occurrence."},
        "evals": "evals/evals.json", "pilot": "evals/pilot/results.json",
        "references": "references/README.md", "gallery": "examples/gallery.json",
        "examples": "tools/tests/rule_examples.json",
        "assets": ["assets/connoisseurship-logo.svg", "assets/connoisseurship-logo.png"],
    }
    short = [
        "# Connoisseurship", "",
        "> Review generic choices in writing, code, games and interfaces. Local scans run offline.", "",
        "Start with [agent instructions](AGENTS.md) and the [skill](SKILL.md). "
        "The [index](index.json) contains the full rule map.", "",
        "## Choose a chapter", "",
        *[f"- [{key}](chapters/{key}.md) for {topic}" for key, topic in ROUTES.items()],
        "", "## Run the tools", "",
        f"- [Slopgate](tools/slopgate.py) scans for {len(rules)} rules. Use `--profile games` for game copy.",
        "- [Grader](tools/grade.py) builds a bundle from one scan.",
        "- [Visual grading](docs/VISUAL.md) compares local screenshots on desktop and mobile.",
        "- [Evaluation cases](evals/evals.json) cover skill routing and output quality.",
        "", "## Guides", "", *[f"- [{title}]({path})" for title, path in GUIDES.items()],
        "", "## Sources", "",
        f"The [registry](corpus/registry.json) records {registry['counts']['unique_status_ids']:,} distinct "
        "status IDs. Links alone cannot verify claims. [MIT license](LICENSE).", "",
    ]
    return {"index.json": json.dumps(index, indent=2, ensure_ascii=False) + "\n",
            "llms.txt": "\n".join(short)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, content in build().items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                sys.stderr.write(f"Run python tools/build_index.py to refresh {name}\n")
                return 1
        else:
            path.write_bytes(content.encode("utf-8"))
    sys.stdout.write("Agent index and llms.txt are current.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
