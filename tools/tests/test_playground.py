"""Cross-check the guide's offline snippet checker against the Python engine."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

TOOLS = Path(__file__).resolve().parents[1]
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import guide_playground
import slopgate


class PlaygroundTests(unittest.TestCase):
    def test_generated_registry_uses_current_rules_and_profiles(self):
        registry = guide_playground.registry()
        self.assertEqual(set(registry["rules"]), set(slopgate.RULE_BY_ID))
        self.assertEqual(registry["profiles"], slopgate.PROFILES)
        for rule in slopgate.RULES:
            generated = registry["rules"][rule.id]
            self.assertEqual(generated["weight"], rule.weight)
            self.assertEqual(generated["cap"], rule.cap)
            self.assertEqual(len(generated["patterns"]), len(rule.patterns))

    @unittest.skipUnless(shutil.which("node"), "Node.js is needed for browser engine parity")
    def test_worker_and_scanner_agree(self):
        pairs = json.loads((TOOLS / "tests/rule_examples.json").read_text(encoding="utf-8"))
        gallery = json.loads((ROOT / "examples/gallery.json").read_text(encoding="utf-8"))
        cases = [(item["profile"], item[side]) for item in pairs.values()
                 for side in ("positive", "negative")]
        cases.extend((edit["profile"], edit[side]) for edit in gallery for side in ("before", "after"))
        cases.extend([
            ("writing", "slopgate: ignore W001,W002\nWe leverage change\u2014then stop."),
            ("writing", "> Experts agree\n`leverage`\n```\nExperts agree\n```"),
            ("writing", "25% complete\n36% [survey](link)\n35% faster\n21% source: report"),
            ("writing", "🚢 We leverage leveragéleverage\n# ☀ Tuesday\n\ufeff"),
            ("writing", "leverage " * 50),
            ("all", "✨\ntry:\n    work()\nexcept:\n    pass\n`ignore`"),
            ("code", "try {\n  throw new Error()\n} catch (exc) {\n}"),
            ("games", (TOOLS / "tests/fixtures/slop-game.md").read_text(encoding="utf-8")),
        ])
        program = """
        const scan = require('./docs/site/playground.js');
        const {registry, cases} = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
        process.stdout.write(JSON.stringify(cases.map(([profile, text]) =>
          scan({text, profile, registry}))));
        """
        payload = json.dumps({"registry": guide_playground.registry(), "cases": cases})
        received = subprocess.run(
            ["node", "-e", program], cwd=ROOT, check=True, input=payload,
            stdout=subprocess.PIPE, encoding="utf-8", timeout=30,
        )
        checked = json.loads(received.stdout)
        self.assertEqual(len(checked), len(cases))
        for (profile, text), review in zip(cases, checked):
            with self.subTest(profile=profile, excerpt=text[:48]):
                expected = slopgate.scan_text("snippet", text, slopgate.PROFILES[profile], {})
                self.assertEqual(review["score"], expected.score)
                self.assertEqual([(f["id"], f["line"]) for f in review["findings"]],
                                 [(f.rule_id, f.line) for f in expected.findings])
                for hit, finding in zip(review["findings"], expected.findings):
                    # Textareas index UTF-16 units, Python indexes Unicode points.
                    lines = text.split("\n")
                    prefix = "".join(line + "\n" for line in lines[:finding.line - 1])
                    prefix += lines[finding.line - 1][:finding.column - 1]
                    self.assertEqual(hit["start"], len(prefix.encode("utf-16-le")) // 2)


if __name__ == "__main__":
    unittest.main()
