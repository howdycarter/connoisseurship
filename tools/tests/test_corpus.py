"""Offline source inventory checks. All sample URLs are synthetic."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_corpus


class CorpusInventory(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.folder = Path(work.name)

    def write(self, name, text):
        (self.folder / name).write_text(text, encoding="utf-8")

    def test_distinct_ids_preserve_all_evidence_and_source_locations(self):
        self.write("batch3-computeruse.md",
                   "[CU] https://x.com/someone/status/9007199254740993?s=20 | A\n"
                   "x.com/i/status/9007199254740993 | CU\n")
        self.write("batch2-writing.md", "# Notes\nhttps://twitter.com/name/status/9007199254740993 | C\n")
        self.write("README.md", "https://x.com/i/status/123\n")
        self.write("other.md", "status/456 https://x.com/i/status/<id> text\n")
        registry = build_corpus.inventory(self.folder)
        self.assertEqual(registry["counts"]["status_mentions"], 3)
        self.assertEqual(registry["counts"]["other_mentions"], 0)
        self.assertEqual(list(registry["statuses"]), ["9007199254740993"])
        entries = registry["statuses"]["9007199254740993"]
        self.assertEqual([entry["evidence"] for entry in entries],
                         ["url_only", "screen_capture", "screen_capture"])
        self.assertEqual([entry["raw_grade"] for entry in entries], ["C", "A", None])
        self.assertEqual(entries[0]["file"], "corpus/batch2-writing.md")
        self.assertEqual(entries[0]["line"], 2)
        self.assertEqual(entries[1]["url"], "https://x.com/someone/status/9007199254740993")
        self.assertEqual(entries[2]["url"], "x.com/i/status/9007199254740993")

    def test_grades_are_scoped_to_their_record_and_note(self):
        self.write("batch2-code.md",
                   "- URL: https://x.com/i/status/1\n\n"
                   "- URL: https://x.com/i/status/2\n- Paraphrase: Summary.\n"
                   "- Theme: code. Grade: C. Source: digest.\n")
        self.write("batch2-ux-design.md",
                   "https://x.com/i/status/3 | Grade: page-embedded (Tickline)\n"
                   "https://x.com/i/status/4 | Grade: snippet-grade\n")
        self.write("new.md", "https://x.com/i/status/5 | A\n")
        entries = build_corpus.inventory(self.folder)["statuses"]
        self.assertIsNone(entries["1"][0]["raw_grade"])
        self.assertEqual(entries["2"][0]["raw_grade"], "C")
        self.assertEqual(entries["2"][0]["evidence"], "secondary")
        self.assertEqual(entries["3"][0]["raw_grade"], "page-embedded (Tickline)")
        self.assertEqual(entries["3"][0]["evidence"], "secondary")
        self.assertEqual(entries["4"][0]["evidence"], "snippet_reported")
        self.assertEqual(entries["5"][0]["evidence"], "url_only")

    def test_other_links_retain_query_and_all_locations(self):
        url = "https://example.org/review?before=43"
        self.write("ideas.md", f"[Review]({url})\n{url}.\n")
        registry = build_corpus.inventory(self.folder)
        self.assertEqual(registry["counts"]["other_mentions"], 2)
        self.assertEqual(registry["counts"]["unique_other_urls"], 1)
        self.assertEqual([item["line"] for item in registry["other_urls"][url]], [1, 2])

    def test_check_is_read_only_handles_crlf_and_rejects_stale_files(self):
        def run(*args):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return build_corpus.main(args, folder=self.folder)
        self.write("input.md", "x.com/i/status/123\n")
        self.assertEqual(run("--check"), 1)
        self.assertFalse((self.folder / "registry.json").exists())
        self.assertEqual(run(), 0)
        readme = self.folder / "README.md"
        readme.write_bytes(readme.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(run("--check"), 0)
        original = (self.folder / "registry.json").read_bytes()
        self.write("input.md", "x.com/i/status/124\n")
        self.assertEqual(run("--check"), 1)
        self.assertEqual((self.folder / "registry.json").read_bytes(), original)
        self.assertEqual(run(), 0)
        self.assertEqual(run("--check"), 0)
        self.write("README.md", "stale")
        self.assertEqual(run("--check"), 1)
        self.assertEqual(readme.read_text(encoding="utf-8"), "stale")

    def test_all_checked_in_locations_point_to_the_exact_link(self):
        root = build_corpus.CORPUS.parent
        registry = json.loads((build_corpus.CORPUS / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual(registry, build_corpus.inventory(build_corpus.CORPUS))
        notes = {}
        for group in ("statuses", "other_urls"):
            for key, occurrences in registry[group].items():
                for ref in occurrences:
                    if ref["file"] not in notes:
                        notes[ref["file"]] = (root / ref["file"]).read_text(encoding="utf-8").splitlines()
                    line = notes[ref["file"]][ref["line"] - 1]
                    self.assertIn(ref.get("url", key), line)
                    if group == "statuses":
                        self.assertTrue(ref["url"].endswith("/status/" + key))


if __name__ == "__main__":
    unittest.main()
