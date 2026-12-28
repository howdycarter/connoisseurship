"""Build the offline field guide from the same rules and examples the tests use."""
import argparse
from base64 import b64encode
from html import escape
import json
from pathlib import Path
import re
from string import Template
import sys

import slopgate

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "docs" / "site"
OUTPUT = ROOT / "docs" / "index.html"
REPO = "https://github.com/howdycarter/connoisseurship/blob/main"
LABELS = {"ui": "UI", "ux": "UX", "artifact": "Artifacts", "labs": "Skills"}
QUESTIONS = {
    "writing": "Could the sentence belong to any author?",
    "content": "What can the reader do next?",
    "brand": "What would a competitor never say?",
    "games": "What choice does the player face?",
    "design": "What survives at half size?",
    "ui": "Which action comes first?",
    "ux": "Can a visitor recover from an error?",
    "code": "What breaks if the helper goes away?",
    "labs": "Which requests should the skill skip?",
    "foundations": "Which principle explains the decision?",
}


def label(key):
    return LABELS.get(key, key.capitalize())


def asset(svg, group, viewbox):
    """Keep the source artwork in one place. Frame its lettering and barrel separately."""
    match = re.search(r'<g id="' + group + r'".*?</g>', svg, re.S)
    if match is None:
        raise ValueError(f"Missing logo group {group}")
    data = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}">{match[0]}</svg>'
    return "data:image/svg+xml;base64," + b64encode(data.encode()).decode("ascii")


def example_code(value):
    # Make invisible characters legible and keep all demo markup inert.
    text = escape(value).replace("\u200b", "⟦U+200B⟧").replace("\u2014", "&#8212;")
    return f"<pre><code>{text}</code></pre>"


def score(entry, key):
    categories = slopgate.PROFILES[entry["profile"]]
    scan = slopgate.scan_text("example", entry[key], categories, {})
    return scan.score


def example(entry):
    chapter = entry["chapter"]
    links = "".join(f'<a href="#{rid}">{rid}</a>' for rid in entry["rules"])
    style = "snippet" if chapter in {"design", "ui", "code", "foundations", "labs"} else "prose"
    return f"""
    <article id="example-{entry['id']}" class="edit {style}" tabindex="-1">
      <h3>{escape(entry['title'])}</h3>
      <p class="brief">{escape(entry['brief'])}</p>
      <dl>
        <dt>Before</dt><dd>{example_code(entry['before'])}</dd>
        <dt>After</dt><dd>{example_code(entry['after'])}</dd>
      </dl>
      <p>{escape(entry['decision'])}</p>
      <p>{escape(entry['keep'])}</p>
      <div class="references">
        <a href="{REPO}/chapters/{chapter}.md">{label(chapter)} chapter</a>{links}
      </div>
    </article>"""


def rule_entry(rule, pair):
    rid = rule.id
    cap = f"{rule.cap} hit" if rule.cap == 1 else f"{rule.cap} hits"
    points = f"{rule.weight} point" if rule.weight == 1 else f"{rule.weight} points"
    return f"""
    <details class="rule" id="{rid}" data-category="{rule.category}" data-level="{rule.severity}">
      <summary><code>{rid}</code><samp>{escape(rule.title)}</samp>
        <span class="level">{rule.severity.capitalize()}</span></summary>
      <div class="rule-body">
        <p><samp>{escape(rule.fix)}</samp></p>
        <dl>
          <dt>Flagged</dt><dd>{example_code(pair['positive'])}</dd>
          <dt>Allowed</dt><dd>{example_code(pair['negative'])}</dd>
        </dl>
        <p>{escape(pair['reason'])}</p>
        <div class="references">
          <a href="#{rid}">Link to {rid}</a>
          <span>{label(rule.category)} · {points} per hit · cap of {cap}</span>
          <span>{escape(rule.source)}</span>
        </div>
      </div>
    </details>"""


def render():
    rules = slopgate.RULES
    pairs = json.loads((ROOT / "tools/tests/rule_examples.json").read_text(encoding="utf-8"))
    edits = json.loads((ROOT / "examples/gallery.json").read_text(encoding="utf-8"))
    known = {r.id for r in rules}
    if set(pairs) != known:
        raise ValueError("Rule examples and scanner registry disagree")
    for entry in edits:
        if not re.fullmatch(r"[a-z0-9-]+", entry["id"]) or entry["chapter"] not in QUESTIONS:
            raise ValueError(f"Unknown chapter or invalid example ID {entry['id']!r}")
        if not set(entry["rules"]).issubset(known):
            raise ValueError(f"Unknown rule in {entry['id']}")
    # The invoice opens the page. Lead the gallery with a different discipline.
    edits.sort(key=lambda entry: entry["id"] == "invoice-run")
    invoice = edits[-1]
    if invoice["id"] != "invoice-run":
        raise ValueError("Missing invoice-run example")
    svg = (ROOT / "assets/connoisseurship-logo.svg").read_text(encoding="utf-8")
    template = Template((SITE / "index.html.in").read_text(encoding="utf-8"))
    return template.substitute(
        styles=(SITE / "guide.css").read_text(encoding="utf-8"),
        script=(SITE / "guide.js").read_text(encoding="utf-8"),
        wordmark=asset(svg, "connoisseurship", "16 306 1742 410"),
        barrel=asset(svg, "barrel-and-grain", "156 12 1462 312"),
        repo=REPO,
        before=escape(invoice["before"]),
        after=escape(invoice["after"]),
        before_score=score(invoice, "before"),
        after_score=score(invoice, "after"),
        examples="\n".join(example(entry) for entry in edits),
        disciplines="\n".join(
            f'<a href="#example-{entry["id"]}">{label(entry["chapter"])}</a>' for entry in edits
        ),
        chapters="\n".join(
            f'<li><a href="{REPO}/chapters/{key}.md"><b>{label(key)}</b>'
            f'<span>{question}</span></a></li>' for key, question in QUESTIONS.items()
        ),
        rule_count=len(rules),
        categories="\n".join(
            f'<option value="{key}">{label(key)}</option>'
            for key in sorted({rule.category for rule in rules})
        ),
        catalog="\n".join(rule_entry(rule, pairs[rule.id]) for rule in rules),
        version=escape(slopgate.VERSION),
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail for missing or stale docs")
    args = parser.parse_args(argv)
    try:
        page = render()
        if args.check:
            if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != page:
                print("Stale docs/index.html. Run python tools/build_docs.py", file=sys.stderr)
                return 1
        else:
            OUTPUT.write_bytes(page.encode("utf-8"))
    except (ValueError, OSError, KeyError, IndexError) as error:
        print(f"Could not build field guide: {error}", file=sys.stderr)
        return 2
    print("docs/index.html is current")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
