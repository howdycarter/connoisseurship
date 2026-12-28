"""Tests for slopgate. Run: python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import slopgate  # noqa: E402

FIX = os.path.join(ROOT, "tests", "fixtures")
CLI = [sys.executable, os.path.join(ROOT, "slopgate.py")]

def scan(name, profile="auto"):
    path = os.path.join(FIX, name)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    cats = (slopgate.PROFILES[profile] if profile != "auto"
            else slopgate.EXT_CATEGORIES[os.path.splitext(name)[1]])
    return slopgate.scan_text(path, text, cats, {})

def rule_ids(res):
    return {f.rule_id for f in res.findings}

class FixtureScores(unittest.TestCase):
    def test_slop_prose_scores_low(self):
        res = scan("slop.md")
        self.assertLess(res.score, 50, res.findings)
        for rid in ("W003", "W008", "W009", "C003", "A005"):
            self.assertIn(rid, rule_ids(res))

    def test_clean_prose_scores_high(self):
        res = scan("clean.md")
        self.assertGreaterEqual(res.score, 90,
                                [(f.rule_id, f.excerpt) for f in res.findings])

    def test_slop_code(self):
        res = scan("slop.py")
        self.assertLess(res.score, 70)
        for rid in ("K001", "K003", "K004", "K015"):
            self.assertIn(rid, rule_ids(res))

    def test_clean_code(self):
        res = scan("clean.py")
        self.assertGreaterEqual(res.score, 95,
                                [(f.rule_id, f.excerpt) for f in res.findings])

    def test_slop_ui(self):
        res = scan("slop.html")
        self.assertLess(res.score, 65)
        for rid in ("U001", "U002", "U007", "U011"):
            self.assertIn(rid, rule_ids(res))

    def test_clean_ui(self):
        res = scan("clean.html")
        self.assertGreaterEqual(res.score, 90,
                                [(f.rule_id, f.excerpt) for f in res.findings])

    def test_slop_game_copy(self):
        res = scan("slop-game.md", profile="games")
        self.assertLess(res.score, 70)
        for rid in ("G001", "G002", "G003", "G006"):
            self.assertIn(rid, rule_ids(res))

class EngineBehavior(unittest.TestCase):
    def test_code_fence_and_quote_masked(self):
        text = "Plain claim with a date, March 2026.\n\n```\ndelve seamless robust\n```\n\n> delve into the tapestry\n"
        res = slopgate.scan_text("x.md", text, slopgate.PROFILES["writing"], {})
        self.assertNotIn("W002", rule_ids(res))

    def test_inline_suppression(self):
        text = "We delve in. <!-- slopgate: ignore W002 -->\n"
        res = slopgate.scan_text("x.md", text, slopgate.PROFILES["writing"], {})
        self.assertNotIn("W002", rule_ids(res))
        self.assertEqual(res.suppressed, 1)

    def test_config_disable_and_allow_words(self):
        cfg = {"disable": ["W001"], "allow_words": ["robust"]}
        res = slopgate.scan_text("x.md", "A robust plan — stated plainly.\n",
                                 slopgate.PROFILES["writing"], cfg)
        self.assertEqual(res.findings, [])

    def test_per_rule_cap(self):
        text = "delve " * 40 + "\n"
        res = slopgate.scan_text("x.md", text, slopgate.PROFILES["writing"], {})
        w002 = [f for f in res.findings if f.rule_id == "W002"]
        self.assertGreater(len(w002), slopgate.RULE_BY_ID["W002"].cap)
        # Deduction is capped even though every hit is reported.
        self.assertGreaterEqual(res.score, 100 - 2 * 6 - 10)

    def test_invisible_characters(self):
        res = slopgate.scan_text("x.md", "hello\u200bworld\n",
                                 slopgate.PROFILES["writing"], {})
        self.assertIn("A001", rule_ids(res))

    def test_every_rule_has_fix_and_source(self):
        for r in slopgate.RULES:
            self.assertTrue(r.fix and r.source and r.title, r.id)
        self.assertGreaterEqual(len(slopgate.RULES), 60)
        cats = {r.category for r in slopgate.RULES}
        self.assertEqual(cats, {"writing", "content", "code", "ui",
                                "games", "artifact"})

class CliContract(unittest.TestCase):
    def run_cli(self, *args, stdin=None):
        return subprocess.run(CLI + list(args), capture_output=True,
                              text=True, input=stdin, cwd=ROOT)

    def test_exit_codes(self):
        self.assertEqual(self.run_cli(os.path.join(FIX, "clean.md")).returncode, 0)
        self.assertEqual(self.run_cli(os.path.join(FIX, "slop.md")).returncode, 1)
        self.assertEqual(self.run_cli("/nonexistent/nope.md").returncode, 2)

    def test_json_output(self):
        out = self.run_cli("--format", "json", os.path.join(FIX, "slop.md"))
        data = json.loads(out.stdout)
        self.assertEqual(data["gate"], "FAIL")
        f = data["files"][0]["findings"][0]
        for key in ("rule_id", "line", "excerpt", "fix", "fingerprint"):
            self.assertIn(key, f)

    def test_sarif_output(self):
        out = self.run_cli("--format", "sarif", os.path.join(FIX, "slop.py"))
        data = json.loads(out.stdout)
        self.assertEqual(data["version"], "2.1.0")
        self.assertTrue(data["runs"][0]["results"])

    def test_stdin_and_list_rules(self):
        out = self.run_cli("-", stdin="Certainly! Great question. I hope this helps.\n")
        self.assertEqual(out.returncode, 1)
        out = self.run_cli("--list-rules")
        self.assertEqual(out.returncode, 0)
        self.assertIn("W001", out.stdout)

    def test_baseline_round_trip(self):
        with tempfile.TemporaryDirectory() as td:
            base = os.path.join(td, "base.json")
            slop = os.path.join(FIX, "slop.md")
            self.assertEqual(
                self.run_cli("--write-baseline", base, slop).returncode, 0)
            out = self.run_cli("--baseline", base, slop)
            self.assertEqual(out.returncode, 0, out.stdout)

    def test_fix_invisible(self):
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "x.md")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write("hello\u200b world, March 2026, Priya Nair.\n")
            self.run_cli("--fix-invisible", p)
            with open(p, encoding="utf-8") as fh:
                self.assertNotIn("\u200b", fh.read())

if __name__ == "__main__":
    unittest.main()

class Regression(unittest.TestCase):
    def test_table_separator_is_not_an_em_dash(self):
        text = "| Repo | License |\n| --- | --- |\n| a | MIT |\n"
        res = slopgate.scan_text("x.md", text, slopgate.PROFILES["writing"], {})
        self.assertNotIn("W001", {f.rule_id for f in res.findings})
