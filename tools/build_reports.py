"""Refresh the README example and scoped badge with a single offline scan."""
import argparse
from pathlib import Path
import sys

if __package__:
    from . import grade, slopgate
else:
    import grade
    import slopgate

ROOT = Path(__file__).resolve().parents[1]


def sample():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    result = slopgate.scan_document("README.md", readme)
    report = grade.summarize([result], "README.md")
    return {
        "demo-grade.json": grade.encode(report),
        "demo-grade.md": grade.render_markdown(report),
        "badge.json": grade.encode(grade.badge(report, label="README")),
        "score-chart.svg": grade.render_svg(report),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    for name, content in sample().items():
        path = ROOT / "reports" / name
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    if stale:
        sys.stderr.write("Stale README reports: " + ", ".join(stale) + "\n")
        return 1
    sys.stdout.write("README reports are current.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
