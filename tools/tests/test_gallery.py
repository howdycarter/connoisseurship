"""Check the published drafts against the same rules that readers can run."""

import ast
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import slopgate


def scan(draft, side):
    categories = slopgate.PROFILES[draft["profile"]]
    return slopgate.scan_text(draft["id"], draft[side], categories, {})


class GalleryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / "examples" / "gallery.json"
        cls.drafts = json.loads(path.read_text(encoding="utf-8"))
        cls.by_id = {draft["id"]: draft for draft in cls.drafts}

    def test_examples_cover_the_chapters_and_have_unique_links(self):
        self.assertEqual(len(self.drafts), len(self.by_id))
        chapters = {path.stem for path in (ROOT / "chapters").glob("*.md")}
        self.assertEqual({draft["chapter"] for draft in self.drafts}, chapters)
        for draft in self.drafts:
            with self.subTest(example=draft["id"]):
                self.assertRegex(draft["id"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                for key in ("title", "brief", "before", "after", "decision", "keep"):
                    self.assertIsInstance(draft[key], str)
                    self.assertTrue(draft[key].strip(), key)
                self.assertNotEqual(draft["before"], draft["after"])
                self.assertIn(draft["profile"], slopgate.PROFILES)

    def test_rules_match_both_drafts_combined(self):
        for draft in self.drafts:
            with self.subTest(example=draft["id"]):
                found = {finding.rule_id for side in ("before", "after")
                         for finding in scan(draft, side).findings}
                self.assertIsInstance(draft["rules"], list)
                self.assertCountEqual(draft["rules"], found)

    def test_invoice_edit_changes_the_meaning_without_changing_the_score(self):
        invoice = self.by_id["invoice-run"]
        for side in ("before", "after"):
            self.assertEqual(scan(invoice, side).score, 100)
        self.assertNotIn("refund", invoice["before"].lower())
        self.assertIn("refund", invoice["after"].lower())

    def test_timing_board_explains_its_deliberate_exception(self):
        timing = self.by_id["split-times"]
        for side in ("before", "after"):
            self.assertIn("U003", {f.rule_id for f in scan(timing, side).findings})
        self.assertIn("U003", timing["keep"])
        self.assertIn("tabular-nums", timing["after"])

    def test_crate_count_samples_are_valid_python(self):
        for side in ("before", "after"):
            ast.parse(self.by_id["crate-count"][side])
