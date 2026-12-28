"""Exercise the composite action's Python step against a disposable checkout."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


TOOLS = Path(__file__).resolve().parents[1]
FIXTURES = TOOLS / "tests" / "fixtures"
RUNNER = TOOLS / "action_runner.py"


class ActionRunnerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.checkout = self.root / "working tree"
        self.checkout.mkdir()
        self.output = self.root / "outputs"
        self.summary = self.root / "summary"

    def invoke(self, *, target=".", profile="auto", minimum="0", expected=0):
        self.output.write_bytes(b"")
        self.summary.write_bytes(b"")
        result = subprocess.run(
            [sys.executable, "-B", str(RUNNER)],
            cwd=self.checkout, encoding="utf-8", capture_output=True, timeout=30,
            env=dict(os.environ, TARGET=target, PROFILE=profile, MIN_SCORE=minimum,
                     GITHUB_OUTPUT=str(self.output), GITHUB_STEP_SUMMARY=str(self.summary),
                     RUNNER_TEMP=str(self.root), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"),
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        fields = dict(line.split("=", 1) for line in self.output.read_text("utf-8").splitlines())
        return fields, self.summary.read_text("utf-8")

    def test_three_formats_share_one_input_even_after_rerun(self):
        # The original action graded its own JSON and badge in the Markdown pass.
        source = self.checkout / "slop.py"
        shutil.copyfile(FIXTURES / source.name, source)
        first, first_summary = self.invoke(minimum="80")
        self.assertEqual(first["passed"], "false")
        self.assertIn("falls below", first_summary)
        bundle = Path(first["report-dir"])
        self.assertEqual(bundle.parent.resolve(), self.root.resolve())
        report = json.loads((bundle / "connoisseurship-report.json").read_text("utf-8"))
        self.assertEqual(report["files_graded"], 1)
        self.assertEqual(first["score"], str(report["score"]))
        self.assertEqual(first["grade"], report["grade"])
        self.assertIn((bundle / "connoisseurship-report.md").read_text("utf-8"), first_summary)
        self.assertIn(f"{report['score']}/100", first_summary)
        badge = json.loads((bundle / "connoisseurship-badge.json").read_text("utf-8"))
        self.assertIn(str(report["score"]), badge["message"])
        self.assertTrue((bundle / "score-chart.svg").is_file())
        results = json.loads((bundle / "connoisseurship.sarif").read_text("utf-8"))["runs"][0]["results"]
        self.assertEqual(len(results), report["flags_total"])
        self.assertGreater(len(results), 0)
        for item in results:
            uri = item["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
            self.assertEqual(Path(uri).name, source.name)
        second, _ = self.invoke(minimum=first["score"])
        self.assertNotEqual(first["report-dir"], second["report-dir"])
        self.assertEqual(second["score"], first["score"])
        self.assertEqual(second["passed"], "true")
        self.assertEqual(list(self.checkout.iterdir()), [source])

    def test_games_profile_advisory_and_literal_filename(self):
        target = "-summer game & store.md"
        shutil.copyfile(FIXTURES / "slop-game.md", self.checkout / target)
        fields, summary = self.invoke(target=target, profile="games")
        self.assertLess(int(fields["score"]), 80)
        self.assertEqual(fields["passed"], "true")
        self.assertIn("Advisory", summary)
        bundle = Path(fields["report-dir"])
        report = json.loads((bundle / "connoisseurship-report.json").read_text("utf-8"))
        self.assertTrue(any(f["category"] == "games" for f in report["files"][0]["findings"]))

    def test_grader_failure_cannot_reuse_an_old_report(self):
        stale = self.checkout / "connoisseurship-report.json"
        stale.write_text('{"grade":"A","score":100}', encoding="utf-8")
        for kwargs in ({"target": "missing.md"}, {"profile": "no-such-profile"}):
            with self.subTest(kwargs=kwargs):
                self.assertEqual(self.invoke(expected=2, **kwargs), ({}, ""))

    def test_invalid_minimum_is_rejected_before_scanning(self):
        for value in ("", "-1", "101", "3.5", "8\n0"):
            with self.subTest(value=value):
                self.assertEqual(self.invoke(minimum=value, expected=2), ({}, ""))
        self.assertEqual(list(self.root.glob("connoisseurship-*")), [])


if __name__ == "__main__":
    unittest.main()
