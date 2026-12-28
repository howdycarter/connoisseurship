import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
HERE = os.path.dirname(os.path.abspath(__file__))
GRADE = os.path.join(HERE, "..", "grade.py")

def run(text, fmt="json", extra=()):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(text); path = f.name
    try:
        p = subprocess.run([sys.executable, GRADE, path, "--format", fmt,
                            "--min-score", "0", *extra],
                           capture_output=True, text=True)
        return p
    finally:
        os.unlink(path)

class Grade(unittest.TestCase):
    def test_clean_scores_high(self):
        p = run("The crew fixed the pump on Tuesday. It runs.\n")
        r = json.loads(p.stdout)
        self.assertEqual(r["brand"], "Connoisseurship grading")
        self.assertGreaterEqual(r["score"], 90)
        self.assertEqual(r["grade"], "A")
        self.assertEqual(set(r["flags"]), {"error", "warning", "advisory"})

    def test_slop_flags_with_fixes(self):
        p = run("In today's fast-paced world, we delve into a seamless, "
                "robust tapestry. It's not a tool, it's a revolution.\n")
        r = json.loads(p.stdout)
        self.assertGreater(r["flags_total"], 0)
        for file in r["files"]:
            for f in file["findings"]:
                self.assertIn(f["severity"], ("error", "warning", "advisory"))
                self.assertTrue(f["fix"])

    def test_markdown_wine_label(self):
        p = run("Plain words. Short lines.\n", fmt="markdown")
        self.assertIn("# Connoisseurship", p.stdout)
        self.assertIn("Wine label", p.stdout)
        self.assertIn("Grade", p.stdout)

    def test_sarif_valid(self):
        p = run("We delve seamlessly.\n", fmt="sarif")
        self.assertEqual(json.loads(p.stdout)["version"], "2.1.0")

    def test_badge_and_gate(self):
        with tempfile.TemporaryDirectory() as d:
            badge = os.path.join(d, "badge.json")
            p = run("Plain words.\n", extra=("--badge", badge))
            self.assertEqual(json.loads(Path(badge).read_text(encoding="utf-8"))["label"], "connoisseurship")

    def test_missing_target_exit_2(self):
        p = subprocess.run([sys.executable, GRADE, "/no/such/path"],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)

class Methodology(unittest.TestCase):
    def test_categories_top_moves_chart(self):
        p = run("In today's fast-paced world, we delve into a seamless tapestry.\n")
        r = json.loads(p.stdout)
        self.assertIn("writing", r["categories"])
        self.assertEqual(r["methodology"]["rule_deduction"], "weight * min(occurrences, cap)")
        self.assertTrue(r["top_5_moves"])
        m = r["top_5_moves"][0]
        for k in ("locations","before","after","score_gain_estimate"):
            self.assertIn(k, m)
        with tempfile.TemporaryDirectory() as d:
            chart = os.path.join(d, "chart.svg")
            run("Plain words.\n", extra=("--chart", chart))
            self.assertIn("<svg", Path(chart).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
