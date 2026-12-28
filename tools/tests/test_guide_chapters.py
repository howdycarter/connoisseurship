"""Guard offline reading against lost chapter content and executable markup."""
from html import escape
from pathlib import Path
import re
import sys
import unittest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import build_docs
import guide_chapters


class GuideChapterTests(unittest.TestCase):
    def test_all_chapters_include_their_headings_and_checklists(self):
        html = guide_chapters.render_chapters(
            build_docs.ROOT, build_docs.QUESTIONS, build_docs.label, build_docs.REPO
        )
        for key, question in build_docs.QUESTIONS.items():
            with self.subTest(chapter=key):
                source = (build_docs.ROOT / "chapters" / f"{key}.md").read_text(encoding="utf-8")
                chapter = html.split(f'id="chapter-{key}"', 1)[1].split("</details>", 1)[0]
                self.assertIn(escape(question), chapter)
                self.assertIn(f'href="{build_docs.REPO}/chapters/{key}.md"', chapter)
                self.assertIn(f'<h3>{escape(source.splitlines()[0][2:])}</h3>', chapter)
                self.assertEqual(len(re.findall(r"<h[3-6]>", chapter)), source.count("\n#") + 1)
                self.assertEqual(chapter.count('type="checkbox"'), source.count("- [ ] "))
        self.assertIn('href="#chapter-ui"', html)
        self.assertNotIn('href="ui.md"', html)

    def test_lists_and_tables_preserve_reading_order(self):
        text = """1. **Listen** to the `bell`.
2. Check the *wording*.

- Give the ferryman
  one line.
- Keep the warning.

| Principle | Test |
| --- | --- |
| Timing | Will the player hear it? |
"""
        html = "\n".join(guide_chapters.chapter_blocks(text, {}, ""))
        self.assertIn("<ol>\n<li><strong>Listen</strong> to the <code>bell</code>.</li>", html)
        self.assertIn("Check the <em>wording</em>.", html)
        self.assertIn("<ul>\n<li>Give the ferryman one line.</li>", html)
        self.assertIn('<th scope="col">Test</th>', html)
        self.assertIn('<td data-label="Test">Will the player hear it?</td>', html)
        with self.assertRaisesRegex(ValueError, "Invalid chapter table"):
            list(guide_chapters.chapter_blocks(text + "| Incomplete |", {}, ""))

    def test_links_stay_local_or_resolve_to_explicit_sources(self):
        text = ("[UI](ui.md) [Skill](../SKILL.md) https://example.org/?a=1&b=2 "
                "<script>alert(1)</script> [bad](javascript:bad) [file](../../outside.md)")
        html = guide_chapters.inline(text, {"ui.md": "ui"}, build_docs.REPO)
        self.assertEqual(re.findall(r'href="([^"]+)"', html), [
            "#chapter-ui", f"{build_docs.REPO}/SKILL.md", "https://example.org/?a=1&amp;b=2"
        ])
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)
        self.assertNotIn("<script>", html)


if __name__ == "__main__":
    unittest.main()
