"""Check the published pilot and exercise scoring edge cases with synthetic answers."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import benchmark


class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.briefs, self.routes = benchmark.cases()
        self.run = {
            "model": "unit test",
            "conditions": "synthetic",
            "pairs": {
                name: {"baseline": "First draft", "guided": "Second draft"}
                for name in ("rewrite", "preserve")
            },
        }

    def test_published_pilot_replays(self):
        pilot = benchmark.EVALS / "pilot"
        run = benchmark.read(pilot / "run.json")
        review = benchmark.read(pilot / "review.json")
        expected = benchmark.read(pilot / "results.json")
        result = benchmark.score(run, self.briefs, self.routes, 31, review)
        self.assertEqual(result, expected)
        self.assertEqual(result["pairs_reviewed"], len(self.briefs))
        self.assertEqual(result["routing"]["assessed"], len(self.routes))

    def test_public_cases_match_the_source(self):
        packet = benchmark.prepare(self.briefs, self.routes)
        self.assertEqual(len(packet["route_questions"]), 20)
        self.assertEqual(sum(answer for _, answer in self.routes.values()), 10)
        self.assertEqual(len(packet["prompts"]), 6)
        self.assertEqual(set(self.briefs), {"landing", "rewrite", "hud", "diff", "evidence", "preserve"})
        for name, brief in self.briefs.items():
            self.assertEqual(packet["prompts"][name], brief["prompt"])
            self.assertTrue(brief["chapters"])
            for chapter in brief["chapters"]:
                self.assertTrue((TOOLS.parent / "chapters" / f"{chapter}.md").is_file())

    def test_balanced_reproducible_and_anonymous(self):
        pairs = self.run["pairs"]
        sheet, key = benchmark.blind(pairs, self.briefs, 42)
        again, _ = benchmark.blind(dict(reversed(list(pairs.items()))), self.briefs, 42)
        self.assertEqual(sheet, again)
        self.assertEqual({entry["A"] for entry in key.values()}, {"baseline", "guided"})
        for hidden in ("model", "conditions", "baseline", "guided", "seed"):
            self.assertNotIn(f'"{hidden}"', json.dumps(sheet))
        for row in sheet["items"].values():
            self.assertIsNone(row["preference"])
            self.assertEqual({row["A"], row["B"]}, {"First draft", "Second draft"})

    def rated(self):
        sheet, key = benchmark.blind(self.run["pairs"], self.briefs, 31)
        for name, row in sheet["items"].items():
            for slot, arm in key[name].items():
                row[f"{slot}_unsupported_facts"] = int(arm == "baseline")
                row[f"{slot}_unnecessary_edits"] = int(arm == "guided")
                if arm == "baseline":
                    row["preference"] = slot if name == "rewrite" else "tie"
            row["reason"] = "Test arithmetic."
        return sheet

    def test_unblinds_and_tracks_partial_assessment(self):
        self.run["routes"] = {"T01": True, "T02": False, "T14": True, "T20": False}
        self.run["pairs"]["rewrite"]["chapters"] = ["writing"]
        self.run["pairs"]["preserve"]["chapters"] = ["design"]
        result = benchmark.score(self.run, self.briefs, self.routes, 31, self.rated())
        self.assertEqual(result["pairs_reviewed"], 2)
        self.assertEqual(result["review"]["preferences"], {"baseline": 1, "guided": 0, "tie": 1})
        self.assertEqual(result["review"]["counts"], {
            "baseline": {"unsupported_facts": 2, "unnecessary_edits": 0},
            "guided": {"unsupported_facts": 0, "unnecessary_edits": 2},
        })
        self.assertEqual(result["routing"], {
            "assessed": 4, "available": 20, "correct": 2, "missed": ["T02"], "false_activations": ["T14"]
        })
        self.assertEqual(result["chapter_match"]["correct"], 1)
        self.assertEqual(result["chapter_match"]["assessed"], 2)

    def test_route_only_and_unmeasured_signals(self):
        sample = benchmark.score(self.run, self.briefs, self.routes, 31, self.rated())
        self.assertIsNone(sample["routing"])
        self.assertIsNone(sample["chapter_match"])
        del self.run["pairs"]
        self.run["routes"] = {key: value[1] for key, value in self.routes.items()}
        result = benchmark.score(self.run, self.briefs, self.routes, 31)
        self.assertEqual(result["routing"]["correct"], 20)
        self.assertIsNone(result["review"])

    def test_rejects_changed_or_incomplete_review(self):
        for field, bad in (("preference", None), ("preference", "guided"), ("reason", "  "),
                           ("A", "Changed"), ("prompt", "Changed"), ("B", "Changed"),
                           ("A_unsupported_facts", -1), ("B_unnecessary_edits", True),
                           ("A_unnecessary_edits", 0.25), ("B_unsupported_facts", "1")):
            with self.subTest(field=field, bad=bad):
                sheet = self.rated()
                sheet["items"]["rewrite"][field] = bad
                with self.assertRaises(ValueError):
                    benchmark.score(self.run, self.briefs, self.routes, 31, sheet)
        with self.assertRaises(ValueError):
            benchmark.score(self.run, self.briefs, self.routes, 32, self.rated())
        sheet = self.rated()
        del sheet["items"]["preserve"]
        with self.assertRaises(ValueError):
            benchmark.score(self.run, self.briefs, self.routes, 31, sheet)

    def test_rejects_invalid_or_incomplete_runs(self):
        for change in ({"routes": {"T01": 1}}, {"routes": {"unknown": False}}, {"pairs": {}},
                       {"pairs": {"rewrite": {"baseline": "missing partner"}}}, {"model": ""},
                       {"pairs": {"unknown": {"baseline": "one", "guided": "two"}}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                benchmark.validate({**self.run, **change}, self.briefs, self.routes)
        with self.assertRaises(ValueError):
            benchmark.score(self.run, self.briefs, self.routes, 31)

    def test_commands_end_to_end(self):
        with tempfile.TemporaryDirectory() as directory:
            def invoke(*args, expected=0):
                result = subprocess.run([sys.executable, str(TOOLS / "benchmark.py"), *args],
                                        cwd=directory, capture_output=True, encoding="utf-8")
                self.assertEqual(result.returncode, expected, result.stderr)
                return result.stdout

            path = Path(directory) / "run.json"
            path.write_text(json.dumps(self.run), encoding="utf-8-sig")
            self.assertEqual(len(json.loads(invoke("prepare"))["route_questions"]), 20)
            invoke("blind", "run.json", "--seed", "31", "--out", "review.json")
            review_path = Path(directory) / "review.json"
            before = review_path.read_bytes()
            invoke("blind", "run.json", "--out", "review.json", expected=2)
            self.assertEqual(before, review_path.read_bytes())
            invoke("score", "run.json", "review.json", "--seed", "31", expected=2)
            review_path.write_text(json.dumps(self.rated()), encoding="utf-8")
            result = json.loads(invoke("score", "run.json", "review.json", "--seed", "31"))
            self.assertEqual(result["review"]["preferences"]["tie"], 1)


if __name__ == "__main__":
    unittest.main()
