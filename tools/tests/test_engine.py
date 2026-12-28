"""End-to-end examples for the scanner, project settings and opt-in file edits."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import slopgate as engine

EXAMPLE = TOOLS.parent / ".slopgate.json.example"
GAME = TOOLS / "tests" / "fixtures" / "slop-game.md"


def ids(result):
    return {f.rule_id for f in result.findings}


class ScannerTests(unittest.TestCase):
    def test_estimate_replays_real_scan_and_dissolves_five_rule_cluster(self):
        text = "We delve into our innovative solutions. Experts say 29% disagree. Get started."
        result = engine.scan_document("page.md", text)
        self.assertEqual(ids(result), {"W002", "W008", "C002", "C004", "C005", "A005"})
        clean = engine.scan_document("second.md", "The register opens at seven.")
        without = engine.scan_document("page.md", text, config={"disable": ["C005"]})
        self.assertNotIn("A005", ids(without))
        self.assertEqual(engine.overall_score([result, clean], omit_rule="C005"),
                         engine.overall_score([without, clean]))
        self.assertEqual(result.score + 3 + 5, without.score)
        self.assertIn("A005", ids(result))

    def test_partial_baseline_removes_stale_cluster_and_updates_counts(self):
        text = "We delve into our innovative solutions. Experts say 29% disagree. Get started."
        result = engine.scan_document("page.md", text)
        old = next(f for f in result.findings if f.rule_id == "C005")
        engine._apply_baseline(result, {old.fingerprint()})
        self.assertEqual(result.metrics["findings"], 4)
        self.assertEqual(result.metrics["distinct_rules"], 4)
        self.assertEqual(result.suppressed, 2)
        self.assertEqual(result.score, engine.overall_score([result]))

    def test_html_does_not_grade_tutorial_examples_or_stylesheet_as_copy(self):
        content = ('<pre><code>Experts say 34% agree.</code></pre><samp>Studies show</samp>\n'
                   '<style>p {width: 100%; transition: all 2s}</style>\n'
                   '<p>We measured a 37% drop in resource use.</p>')
        result = engine.scan_document("https://example.org/", content, extension=".html")
        self.assertEqual([(f.rule_id, f.line) for f in result.findings],
                         [("U007", 2), ("C002", 3)])

    def test_python_examples_and_cli_output_leave_real_debugging_visible(self):
        code = ('"""Example: assert True"""\n'
                'def main():\n    print("Ready")\n'
                'def total(cents):\n    print(cents)\n    return sum(cents)\n')
        result = engine.scan_document("orders.py", code)
        self.assertEqual([(f.rule_id, f.line) for f in result.findings], [("K003", 5)])

    def test_formatted_string_examples_keep_offsets_across_python_versions(self):
        code = ('msg = f"print({n})"\n'
                'note = f"TODO {name}"\n'
                'nested = f"""line\n{f\'TODO {name}\'}"""\n'
                'print(n)\n')
        result = engine.scan_document("labels.py", code)
        self.assertEqual([(f.rule_id, f.line, f.column) for f in result.findings],
                         [("K003", 5, 1)])

    def test_sources_use_a_citation_marker(self):
        yes = "A 37% drop in resource use."
        no = ["Order status: 50% complete.", yes + " Source: Q1 meter log.",
              yes + " [meter readings](./Q1.csv)"]
        self.assertIn("C002", ids(engine.scan_document("note.md", yes)))
        for sample in no:
            self.assertNotIn("C002", ids(engine.scan_document("note.md", sample)))

    def test_html_evidence_can_be_an_anchor_but_not_an_image_url(self):
        html = ('<p><a href="https://example.org">Report</a>: a 10% reduction.</p>\n'
                '<p><img src="https://example.org/test.png"> A 10% reduction.</p>')
        result = engine.scan_document("test.html", html)
        self.assertEqual([f.line for f in result.findings if f.rule_id == "C002"], [2])

    def test_svg_geometry_is_not_a_statistic_but_a_caption_can_be(self):
        svg = '<svg width="100%" height="100%">\n<text>Saved 53% on fares.</text></svg>'
        report = engine.scan_document("chart.svg", svg)
        self.assertEqual([f.line for f in report.findings if f.rule_id == "C002"], [2])


class ProjectProfiles(unittest.TestCase):
    def test_example_profiles_and_route_precedence(self):
        config = engine.load_config(EXAMPLE)
        game_copy = GAME.read_text(encoding="utf-8")
        config["routes"]["*.md"] = "content"
        routed = engine.scan_document("store/de/en.md", game_copy, config=config)
        override = engine.scan_document("store/de/en.md", game_copy, "writing", config)
        self.assertEqual(routed.profile, "games")
        self.assertLess(routed.score, override.score)
        self.assertEqual(override.profile, "writing")
        self.assertIn("games", routed.categories)
        self.assertNotIn("games", override.categories)
        literal = "The tapestry measures 63 inches."
        self.assertNotIn("W002", ids(engine.scan_document("catalog/item.md", literal, config=config)))
        self.assertIn("W002", ids(engine.scan_document("home.md", literal, config=config)))

    def test_local_and_global_settings_combine_without_leaking(self):
        config = {
            "allow_words": ["tapestry"], "disable": ["W001"],
            "severity": {"W008": "warning"},
            "profiles": {"copy": {"extends": "writing", "allow_words": ["robust"],
                                  "disable": ["C005"], "severity": {"W008": "advisory"}}},
            "profile": "copy",
        }
        text = "Experts say our robust tapestry is innovative\u2014today."
        local = engine.scan_document("test.md", text, config=config)
        normal = engine.scan_document("test.md", text, "writing", config)
        self.assertEqual(local.profile, "copy")
        self.assertEqual([(f.rule_id, f.severity) for f in local.findings], [("W008", "advisory")])
        self.assertEqual(ids(normal), {"W008", "W002", "C005"})
        self.assertEqual(normal.findings[0].severity, "warning")

    def test_cli_discovers_project_settings_and_normalizes_paths(self):
        with tempfile.TemporaryDirectory() as td:
            directory = Path(td)
            shutil.copyfile(EXAMPLE, directory / ".slopgate.json")
            (directory / "store").mkdir()
            (directory / "vendor").mkdir()
            shutil.copyfile(GAME, directory / "store" / "listing.md")
            shutil.copyfile(GAME, directory / "vendor" / "demo.md")
            proc = subprocess.run([sys.executable, "-B", engine.__file__, "--format", "json",
                                   ".", "./store/listing.md"], capture_output=True, cwd=td, timeout=20)
            self.assertEqual(proc.returncode, 1, proc.stderr)
            files = json.loads(proc.stdout)["files"]
            self.assertEqual([(f["path"], f["profile"]) for f in files],
                             [("store/listing.md", "games")])

    def test_invalid_settings_never_fall_back_to_auto(self):
        invalid = [
            [], {"unkown": 1}, {"disable": ["W000"]}, {"allow_words": "result"},
            {"min_score": -1}, {"fail_on": "other"}, {"ignore": [True]},
            {"severity": {"W001": "ignore"}}, {"routes": {"*.md": "bad"}},
            {"profiles": {"games": {}}}, {"profiles": {"brand": {"extends": "brand"}}},
        ]
        for config in invalid:
            with self.subTest(config=config), self.assertRaises(ValueError):
                engine.scan_document("test.md", "Note.", config=config)
        with self.assertRaises(ValueError):
            engine.scan_document("test.md", "Note.", profile="misspelled")


class FileEdits(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / "text.md"

    def clean(self, path=None, expected=0):
        with redirect_stderr(io.StringIO()) as errors, redirect_stdout(io.StringIO()):
            code = engine.main(["--fix-invisible", str(path or self.path)])
        self.assertEqual(code, expected, errors.getvalue())
        return errors.getvalue()

    def test_fix_preserves_script_joiners_emoji_bom_newlines_and_mode(self):
        joined = "\ufeff\U0001f469\u200d\U0001f4bb\r\nمی\u200cروم "
        self.path.write_bytes((joined + "\u200bInvoice\r\nPaid\n").encode("utf-8"))
        mode = stat.S_IMODE(self.path.stat().st_mode)
        self.clean()
        self.assertEqual(self.path.read_bytes(), (joined + "Invoice\r\nPaid\n").encode("utf-8"))
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), mode)
        self.assertEqual(self.clean(), "")

    def test_ambiguous_controls_are_reported_and_left_in_place(self):
        original = "Invo\u200bice \u202eABC\u202c".encode("utf-8")
        self.path.write_bytes(original)
        self.clean(expected=1)
        self.assertEqual(original, self.path.read_bytes())
        result = engine.scan_paths([self.path])[0]
        self.assertIn("A001", ids(result))
        self.assertIn("U+202E", result.findings[1].fix)

    def test_empty_package_marker_cannot_inflate_scores(self):
        (self.root / "__init__.py").touch()
        self.path.write_bytes(b"Experts say 11% agree.")
        with redirect_stderr(io.StringIO()) as errors:
            results = engine.scan_paths([self.root])
        self.assertEqual(len(results), 1)
        self.assertIn("__init__.py", errors.getvalue())

    def test_scanner_can_never_strip_its_own_rules(self):
        copy = self.root / "engine.py"
        shutil.copyfile(engine.__file__, copy)
        self.clean(copy)
        self.assertEqual(copy.read_bytes(), Path(engine.__file__).read_bytes())
        self.assertNotIn("A001", ids(engine.scan_document("note.md", "note-book")))

    def test_refuses_directory_binary_empty_invalid_utf8_and_oversize(self):
        for raw in (b"", b"ab\x00cd", b"\xff\xfe", b"x" * (engine.MAX_BYTES + 1)):
            with self.subTest(head=raw[:4]):
                self.path.write_bytes(raw)
                self.clean(expected=2)
                self.assertEqual(raw, self.path.read_bytes())
        self.path.write_bytes("draft\u200b copy".encode())
        self.clean(self.root, expected=2)
        self.assertEqual(self.path.read_bytes(), "draft\u200b copy".encode())

    def test_replacement_failure_leaves_original_and_no_temporary_file(self):
        original = "draft\u200b copy".encode()
        self.path.write_bytes(original)
        with patch.object(os, "replace", side_effect=PermissionError("in use")):
            self.clean(expected=2)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.root.iterdir()), [self.path])

    def test_refuses_linked_input(self):
        original = "draft\u200b copy".encode()
        self.path.write_bytes(original)
        alias = self.root / "alias.md"
        os.link(self.path, alias)
        self.clean(alias, expected=2)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(alias.read_bytes(), original)
        alias.unlink()
        try:
            alias.symlink_to(self.path)
        except OSError:
            # Creating symlinks requires privileges on some Windows installations.
            with patch.object(os.path, "islink", return_value=True):
                self.clean(self.path, expected=2)
        else:
            self.clean(alias, expected=2)
        self.assertEqual(self.path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
