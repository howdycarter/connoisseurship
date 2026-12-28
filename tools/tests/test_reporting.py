"""Exercise grade.py through its real entry point with isolated inputs."""
import contextlib
from http.client import IncompleteRead
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import grade
import slopgate


def call(*args, expected=0):
    stdout, stderr = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        status = grade.main(list(map(str, args)))
    if status != expected:
        raise AssertionError(f"Got {status}, expected {expected}. {stderr.getvalue()}")
    return stdout.getvalue()


def matches(report):
    return [(f["rule_id"], f["line"], f["column"]) for f in report["files"][0]["findings"]]


class Reports(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)

    def test_once_per_bundle_with_nested_repeat(self):
        shutil.copyfile(HERE / "fixtures/slop.py", self.root / "slop.py")
        output = self.root / "reports"
        with patch.object(slopgate, "scan_document", wraps=slopgate.scan_document) as scan:
            call(self.root, "--bundle", output, expected=1)
            self.assertEqual(scan.call_count, 1)
        first = {p.name: p.read_bytes() for p in output.iterdir()}
        self.assertEqual(set(first), set(grade.BUNDLE.values()))
        call(self.root, "--bundle", output, expected=1)
        self.assertEqual(first, {p.name: p.read_bytes() for p in output.iterdir()})
        report = json.loads(first[grade.BUNDLE["json"]])
        self.assertEqual((report["score"], report["files_graded"]), (60, 1))
        self.assertIn(b"60/100", first[grade.BUNDLE["markdown"]])
        self.assertIn(b"60/100", first[grade.BUNDLE["badge"]])
        self.assertIn("60/100", "".join(ElementTree.fromstring(first[grade.BUNDLE["chart"]]).itertext()))
        sarif = json.loads(first[grade.BUNDLE["sarif"]])["runs"][0]["results"]
        self.assertEqual([f["ruleId"] for f in sarif], [x[0] for x in matches(report)])

    def test_static_html_identical_over_url_including_sarif(self):
        page = HERE / "fixtures/slop.html"
        url = "https://fixture.invalid/store?preview=1"
        local = json.loads(call(page, "--format", "json", expected=1))
        with patch("urllib.request.urlopen", return_value=io.BytesIO(page.read_bytes())) as read:
            call(url, "--bundle", self.root, expected=1)
            read.assert_called_once()
        report = json.loads((self.root / grade.BUNDLE["json"]).read_bytes())
        self.assertEqual(report["score"], local["score"])
        self.assertIn("ui", report["files"][0]["categories"])
        self.assertEqual(matches(local), matches(report))
        sarif = json.loads((self.root / grade.BUNDLE["sarif"]).read_bytes())["runs"][0]["results"]
        self.assertTrue(sarif)
        for item in sarif:
            self.assertEqual(item["locations"][0]["physicalLocation"]["artifactLocation"]["uri"], url)

    def test_url_limit_prevents_a_partial_grade(self):
        with patch("urllib.request.urlopen", return_value=io.BytesIO(b"a" * (grade.MAX_URL_BYTES+1))):
            call("https://fixture.invalid/doc", "--bundle", self.root, expected=2)
        self.assertFalse(list(self.root.iterdir()))

    def test_incomplete_response_does_not_generate_reports(self):
        with patch("urllib.request.urlopen", side_effect=IncompleteRead(b"partial")):
            call("https://fixture.invalid/doc", "--bundle", self.root, expected=2)
        self.assertFalse(list(self.root.iterdir()))

    def test_profile_and_custom_route(self):
        page = HERE / "fixtures/slop-game.md"
        config = self.root / "rules.json"
        config.write_text(json.dumps({"profiles": {"harbor": {"extends": "games"}},
                                      "routes": {page.name: "harbor"}}), encoding="utf-8")
        selected = json.loads(call(page, "--config", config, "--format", "json", expected=1))
        manual = json.loads(call(page, "--profile", "games", "--format", "json", expected=1))
        self.assertEqual(matches(selected), matches(manual))
        self.assertEqual(selected["profiles"], ["harbor"])
        self.assertEqual(selected["categories"]["games"]["files"], 1)
        self.assertEqual(selected["categories"]["ui"]["score"], None)
        self.assertEqual(selected["score"], 49)

    def test_every_gain_matches_a_fresh_scan_at_caps_and_cluster_boundary(self):
        (self.root / "one.md").write_text("delve " * 35 + "Get started. Experts say it is 60% "
                                          "faster. Revolutionary.\n", encoding="utf-8")
        (self.root / "two.py").write_text("cost = 200\n", encoding="utf-8")
        results = slopgate.scan_paths([self.root])
        report = grade.summarize(results, ".")
        self.assertIn("A005", {f.rule_id for f in results[0].findings})
        self.assertEqual(len(report["top_5_moves"]), 5)
        for move in report["top_5_moves"]:
            rid = move["rule_id"]
            fresh = slopgate.scan_paths([self.root], config={"disable": [rid]})
            expected = slopgate.overall_score(fresh)
            self.assertEqual(report["score"] + move["score_gain_estimate"], expected, rid)
            self.assertLessEqual(expected, 100)

    def test_output_collision_fails_without_touching_source(self):
        page = self.root / "chapter.md"
        page.write_bytes(b"Check the tide.\n")
        call(page, "--out", page, expected=2)
        call(page, "--badge", self.root / "out", "--chart", self.root / "out", expected=2)
        self.assertEqual(page.read_bytes(), b"Check the tide.\n")

    def test_report_keeps_markup_inside_a_code_span(self):
        self.assertEqual(grade.literal("a | b\n`x`"), "`` a \\| b `x` ``")
        text = "![photo](https://fixture.invalid/photo)"
        self.assertEqual(grade.literal(text), f"` {text} `")


if __name__ == "__main__":
    unittest.main()
