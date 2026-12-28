"""The visual guide is a presentation of the tested fixtures, not a second source."""
from html import unescape
import json
from pathlib import Path
import re
import sys
import unittest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import build_docs
import slopgate


def source_texts(html):
    """The only real tags inside source samples should be the guide's marks."""
    for sample in re.findall(r"<pre><code>(.*?)</code></pre>", html, re.S):
        yield unescape(re.sub(r"</?mark>", "", sample))


class GuideExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pairs = TOOLS / "tests" / "rule_examples.json"
        gallery = build_docs.ROOT / "examples" / "gallery.json"
        cls.pairs = json.loads(pairs.read_text(encoding="utf-8"))
        cls.edits = {item["id"]: item for item in json.loads(gallery.read_text(encoding="utf-8"))}

    def test_every_highlight_preserves_the_scanner_examples(self):
        self.assertEqual(set(self.pairs), set(build_docs.RULE_FOCUS))
        for rid, pair in self.pairs.items():
            with self.subTest(rule=rid):
                html = build_docs.rule_entry(slopgate.RULE_BY_ID[rid], pair)
                original = [pair[key].replace("\u200b", "⟦U+200B⟧") for key in ("positive", "negative")]
                self.assertEqual(list(source_texts(html)), original)
                self.assertIn("<mark>", html)
                self.assertIn(f'href="#{rid}"', html)
                self.assertIn('class="copy-rule" hidden', html)
        w002 = build_docs.rule_entry(slopgate.RULE_BY_ID["W002"], self.pairs["W002"])
        self.assertIn("<mark>leverage</mark>", w002)
        self.assertIn("<mark>schedule</mark>", w002)

    def test_examples_link_to_local_chapters_and_named_rules(self):
        for entry in self.edits.values():
            html = build_docs.example(entry)
            self.assertIn(f'href="#chapter-{entry["chapter"]}"', html)
            for rid in entry["rules"]:
                self.assertIn(f'href="#{rid}"', html)
                self.assertIn(slopgate.RULE_BY_ID[rid].title, unescape(html))

    def test_rendered_examples_keep_their_sources_available_offline(self):
        for key, language in (("empty-dispatch", "HTML"), ("split-times", "CSS")):
            entry = self.edits[key]
            html = build_docs.example(entry)
            self.assertEqual(list(source_texts(html)), [entry["before"], entry["after"]])
            self.assertEqual(html.count(f"<summary>View {language}</summary>"), 2)
        ui = build_docs.example(self.edits["empty-dispatch"])
        self.assertEqual(ui.count('class="dispatch" hidden'), 1)
        self.assertNotIn('<a href="?street=', ui)
        times = build_docs.example(self.edits["split-times"])
        self.assertEqual(times.count("<td>11.11</td>"), 2)

    def test_highlighted_and_preview_source_cannot_inject_html(self):
        source = '</code><img src="x"><mark>&'
        html = build_docs.example_code(source, '<img src="x">')
        self.assertNotIn("<img", html)
        self.assertEqual(list(source_texts(html)), [source])
        for key in ("split-times", "empty-dispatch"):
            entry = {**self.edits[key], "after": source}
            self.assertNotIn("<img", build_docs.example(entry))
