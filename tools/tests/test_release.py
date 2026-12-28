"""Check public links, agent inventory, and the scope of the example badge."""
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import build_index
import build_reports
import slopgate


class PublicArtifacts(unittest.TestCase):
    def test_example_targets_only_readme(self):
        samples = build_reports.sample()
        for filename, value in samples.items():
            self.assertEqual((ROOT / "reports" / filename).read_text(encoding="utf-8"), value)
        report = json.loads(samples["demo-grade.json"])
        badge = json.loads(samples["badge.json"])
        self.assertEqual([f["path"] for f in report["files"]], ["README.md"])
        self.assertEqual(badge["label"], "README")
        self.assertEqual(badge["message"], f"{report['grade']} {report['score']}/100")
        self.assertGreaterEqual(report["score"], 90)
        self.assertFalse(report["flags"]["error"])

    def test_machine_index_and_short_map(self):
        maps = build_index.build()
        for filename, text in maps.items():
            self.assertEqual((ROOT / filename).read_text(encoding="utf-8"), text)
        index = json.loads(maps["index.json"])
        self.assertEqual([r["id"] for r in index["rules"]], list(slopgate.RULE_BY_ID))
        for path in [*index["entrypoints"].values(), *index["guides"].values(),
                     *index["assets"], *index["corpus"]["files"],
                     *(t["path"] for t in index["tools"])]:
            self.assertTrue((ROOT / path).is_file(), path)

    def test_public_guides_point_to_real_files(self):
        pages = [ROOT / name for name in ("AGENTS.md", "README.md", "SKILL.md", "CHANGELOG.md",
                                         "CONTRIBUTING.md", "llms.txt", "examples/README.md",
                                         "evals/pilot/README.md", "corpus/README.md")]
        for page in pages + list((ROOT / "docs").glob("*.md")):
            for url in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if url.startswith(("https://", "http://", "#")):
                    continue
                target = page.parent / url.split("#")[0]
                self.assertTrue(target.is_file(), f"Broken link in {page.name}: {url}")
