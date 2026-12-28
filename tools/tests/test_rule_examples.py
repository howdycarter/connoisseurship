"""The rule reference and detector share these fictional ferry examples."""

import json
from pathlib import Path
import sys
import unittest

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
import slopgate

EXAMPLES = json.loads((TESTS / "rule_examples.json").read_text(encoding="utf-8"))
# A pill badge also uses a large radius. A cluster needs five other rules.
OVERLAPS = {
    "U011": {"U009"},
    "A005": {"C004", "C005", "W002", "W004", "W008"},
}


def scan_example(rid, side="positive", *, disable=None):
    pair = EXAMPLES[rid]
    # Preserve Python string masking and HTML markup handling in the published samples.
    if rid in {"K001", "K002", "K004", "K014", "K015"}:
        filename = "ferry.py"
    else:
        filename = {"ui": "ferry.html", "code": "ferry.ts"}.get(pair["profile"], "ferry.md")
    config = {"disable": [disable]} if disable else {}
    return slopgate.scan_document(filename, pair[side], pair["profile"], config)


class RuleExamples(unittest.TestCase):
    def test_reference_covers_registry(self):
        self.assertCountEqual(EXAMPLES, [rule.id for rule in slopgate.RULES])
        for rid, pair in EXAMPLES.items():
            with self.subTest(rule=rid):
                self.assertEqual(set(pair), {"profile", "positive", "negative", "reason"})
                for field, value in pair.items():
                    self.assertIsInstance(value, str, field)
                    self.assertTrue(value.strip(), field)
                self.assertIn(slopgate.RULE_BY_ID[rid].category, slopgate.PROFILES[pair["profile"]])

    def test_documented_examples_and_counterexamples(self):
        for rid in EXAMPLES:
            with self.subTest(rule=rid, case="positive"):
                result = scan_example(rid)
                expected = {rid} | OVERLAPS.get(rid, set())
                self.assertCountEqual([f.rule_id for f in result.findings], expected)
                deduction = sum(slopgate.RULE_BY_ID[r].weight for r in expected)
                self.assertEqual(result.score, 100 - deduction)
            with self.subTest(rule=rid, case="negative"):
                clean = scan_example(rid, "negative")
                self.assertEqual(clean.findings, [])
                self.assertEqual(clean.score, 100)

    def test_disabling_one_rule_preserves_other_findings(self):
        for rid in EXAMPLES:
            with self.subTest(rule=rid):
                result = scan_example(rid, disable=rid)
                self.assertCountEqual([f.rule_id for f in result.findings], OVERLAPS.get(rid, set()))

    def test_cluster_counts_distinct_active_rules(self):
        cluster = EXAMPLES["A005"]
        repeated = cluster["positive"] + "\n" + EXAMPLES["W008"]["positive"]
        result = slopgate.scan_document("ferry.md", repeated, cluster["profile"], {"disable": ["W004"]})
        self.assertEqual(len(result.findings), 5)
        self.assertEqual({f.rule_id for f in result.findings}, OVERLAPS["A005"] - {"W004"})

    def test_punctuation_at_end_of_match(self):
        for rid, text in (
            ("W009", "Certainly! The ferry departs at noon."),
            ("W018", "Full stop."),
            ("W019", "What do you think?"),
            ("K015", "expect(true).toBe(true);"),
        ):
            with self.subTest(rule=rid):
                result = slopgate.scan_document("ferry.txt", text, EXAMPLES[rid]["profile"])
                self.assertEqual([f.rule_id for f in result.findings], [rid])

    def test_specificity_pair_both_reach_length_threshold(self):
        for side in ("positive", "negative"):
            self.assertGreaterEqual(len(EXAMPLES["C006"][side].split()), 150)


if __name__ == "__main__":
    unittest.main()
