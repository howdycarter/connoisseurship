"""Check the offline guide against its sources without a browser dependency."""
from contextlib import redirect_stderr, redirect_stdout
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import build_docs
import guide_chapters
import slopgate


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = build_docs.render()
        cls.page = Page(cls.html)

    def test_output_is_current_and_reproducible(self):
        self.assertEqual(self.html, build_docs.OUTPUT.read_text(encoding="utf-8"))
        self.assertEqual(self.html, build_docs.render())

    def test_check_fails_without_rewriting_stale_files(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "index.html"
            with patch.object(build_docs, "OUTPUT", output), redirect_stderr(io.StringIO()):
                self.assertEqual(build_docs.main(["--check"]), 1)
                self.assertFalse(output.exists())
                output.write_bytes(b"old")
                self.assertEqual(build_docs.main(["--check"]), 1)
                self.assertEqual(output.read_bytes(), b"old")
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(build_docs.main([]), 0)
                    self.assertEqual(build_docs.main(["--check"]), 0)

    def test_every_rule_and_edit_is_reachable_without_javascript(self):
        ids = [a["id"] for _, a in self.page.tags if "id" in a]
        self.assertEqual(len(ids), len(set(ids)))
        rules = {a["id"]: (a["data-category"], a["data-level"])
                 for tag, a in self.page.tags if tag == "details" and "data-category" in a}
        self.assertEqual(rules, {r.id: (r.category, r.severity) for r in slopgate.RULES})
        gallery = build_docs.ROOT / "examples/gallery.json"
        for item in json.loads(gallery.read_text(encoding="utf-8")):
            self.assertIn("example-" + item["id"], ids)
        for _, attrs in self.page.tags:
            link = attrs.get("href", "")
            if link.startswith("#"):
                self.assertIn(link[1:], ids)
            elif link.startswith(build_docs.REPO + "/"):
                target = link[len(build_docs.REPO) + 1:]
                self.assertTrue((build_docs.ROOT / target).is_file(), target)
        self.assertEqual(set(build_docs.QUESTIONS),
                         {p.stem for p in (build_docs.ROOT / "chapters").glob("*.md")})

    def test_artwork_is_embedded_and_examples_are_inert(self):
        sources = [a["src"] for _, a in self.page.tags if "src" in a]
        self.assertEqual(len(sources), 2)
        self.assertTrue(all(src.startswith("data:image/svg+xml;base64,") for src in sources))
        self.assertNotIn("link", [tag for tag, _ in self.page.tags])
        self.assertEqual(sum(tag == "script" for tag, _ in self.page.tags), 1)
        self.assertIn("⟦U+200B⟧", self.html)
        self.assertNotIn("\u200b", self.html)
        sample = Page(build_docs.example_code('<p role="status">A & B</p>'))
        self.assertEqual([tag for tag, _ in sample.tags], ["pre", "code"])

    def test_guide_meets_its_own_ui_gate(self):
        # The reference chapters quote the very patterns the scanner flags.
        # Exclude the text of exact reproductions of those sources. Keep the
        # markup, checklist controls, navigation and the guide's own copy.
        interface = self.html
        paths = {f"{key}.md": key for key in build_docs.QUESTIONS}
        for filename in paths:
            text = (build_docs.ROOT / "chapters" / filename).read_text(encoding="utf-8")
            chapter = "\n".join(guide_chapters.chapter_blocks(
                text, paths, build_docs.REPO, key=paths[filename]))
            self.assertEqual(interface.count(chapter), 1, filename)
            markup = re.sub(r">[^<]*<", "><", chapter)
            interface = interface.replace(chapter, markup, 1)
        scan = slopgate.scan_document("index.html", interface, profile="ui", config={})
        self.assertGreaterEqual(scan.score, 90, scan.findings)
        self.assertFalse([f for f in scan.findings if f.severity == "error"])

    def test_reading_order_and_sample_results(self):
        ids = [a["id"] for tag, a in self.page.tags if tag == "section" and "id" in a]
        self.assertEqual(ids, ["gallery", "check", "rules", "chapters", "install"])
        self.assertIn("Clean sample · 100/100", self.html)
        self.assertIn("Game listing · 49/100", self.html)
        self.assertIn("<mark>nine minutes, down from 41</mark>", self.html)
        self.assertIn("<mark>a day late</mark>", self.html)
        self.assertEqual(self.html.count('class="draft"'), 2)
        self.assertEqual(self.html.count('class="command"'), 3)
