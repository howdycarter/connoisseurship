import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from itertools import combinations
from pathlib import Path
from urllib.parse import urlsplit

try:
    import numpy
    from PIL import Image, ImageDraw
except ImportError:
    Image = None

GRADE = Path(__file__).resolve().parents[1] / "grade.py"
SIZES = {"desktop": (1080, 1600), "mobile": (390, 1800)}


def screen(size, design):
    paper, ink, accent = ("#fff7ee", "#162337", "#d05624")
    if design == "recolor":
        paper, ink, accent = ("#eaffed", "#30134f", "#12816f")
    image = Image.new("RGB", size, paper)
    if design == "blank":
        return image
    width, height = size
    box = ImageDraw.Draw(image).rectangle
    if design == "feed":
        for y in range(0, height, 300):
            box((0, y, width, y + 150), ink)
            box((30, y + 35, width // 2, y + 100), paper)
            box((30, y + 180, width - 30, y + 205), accent)
            for line in (225, 245, 265):
                box((30, y + line, width - 55, y + line + 6), ink)
        return image
    box((0, 0, width, 74), ink)
    box((25, 22, 126, 52), paper)
    box((width // 2, 100, width - 24, 790), accent)
    for y in (185, 256, 327):
        box((24, y, width // 2 - 25, y + 48), ink)
    box((24, 460, width // 3, 525), accent)
    for y in range(850, height, 180):
        box((24, y, width // 3, y + 132), ink)
        for line in (12, 36, 60, 84):
            box((width // 3 + 20, y + line, width - 42, y + line + 9), ink)
    return image


class ReportHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.payload = ""
        self.in_payload = False

    def handle_starttag(self, tag, attrs):
        self.links.extend(value for key, value in attrs if key in ("src", "href"))
        attrs = dict(attrs)
        self.in_payload = (tag == "script" and attrs.get("id") == "payload"
                           and attrs.get("type") == "application/json")

    def handle_data(self, data):
        if self.in_payload:
            self.payload += data

    def handle_endtag(self, tag):
        self.in_payload = False


@unittest.skipIf(Image is None, "Visual grading needs Pillow and NumPy")
class VisualGrade(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.manifest = self.root / "captures" / "sites.json"
        self.sites = []
        self.add_site("a", "split", "split")
        self.add_site("b", "split", "split")

    def add_site(self, key, desktop, mobile):
        site = {"id": key, "name": key.upper()}
        folder = self.manifest.parent / key
        folder.mkdir(parents=True)
        for view, design in (("desktop", desktop), ("mobile", mobile)):
            path = folder / (view + ".png")
            # The duplicate has identical pixels in a different PNG encoding.
            screen(SIZES[view], design).save(path, compress_level=1 if key == "b" else 6)
            site[view] = path.relative_to(self.manifest.parent).as_posix()
        self.sites.append(site)

    def grade(self, fmt="json", *args, status=0, target=None):
        if target is None:
            data = {"title": "Landing pages", "sites": self.sites}
            self.manifest.write_text(json.dumps(data), encoding="utf-8")
            target = self.manifest
        result = subprocess.run(
            [sys.executable, GRADE, target, "--visual", "--format", fmt,
             "--min-score", "0", *args], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, status, result.stderr)
        if status == 2:
            self.assertFalse(result.stdout.strip())
            self.assertTrue(result.stderr.strip())
            self.assertNotIn("Traceback", result.stderr)
        return result

    def test_all_pairs_and_view_specific_matches(self):
        self.add_site("c", "recolor", "recolor")
        self.add_site("d", "feed", "split")
        self.add_site("e", "blank", "blank")
        report = json.loads(self.grade().stdout)
        self.assertEqual(report["title"], "Landing pages")
        self.assertIsNone(report["reviewer"])
        self.assertIn("threshold", report)
        sites = {s["id"]: s for s in report["sites"]}
        self.assertCountEqual((s["id"] for s in report["sites"]), "abcde")
        pairs = {tuple(sorted((p["a"], p["b"]))): p for p in report["pairs"]}
        self.assertEqual(len(pairs), len(report["pairs"]))
        self.assertCountEqual(pairs, combinations("abcde", 2))
        duplicate, recolor, reflow = (pairs["a", key] for key in "bcd")
        self.assertEqual(duplicate["score"], 100)
        for view, size in SIZES.items():
            page = sites["a"][view]
            self.assertEqual((page["width"], page["height"]), size)
            self.assertTrue(0 < page["fold"] <= page["height"])
            for source in self.sites:
                self.assertEqual(sites[source["id"]][view]["path"], source[view])
            self.assertTrue(page["metrics"])
            self.assertTrue(page["grade"])
            self.assertLess(sites["e"][view]["score"], 50)
            self.assertTrue(sites["e"][view]["flags"])
            self.assertIs(duplicate[view]["exact"], True)
            self.assertEqual(duplicate[view]["score"], 100)
            for pair in pairs.values():
                for key in ("score", "opening", "full", "layout", "palette"):
                    self.assertTrue(0 <= pair[view][key] <= 100, (pair, view, key))
        self.assertIs(reflow["mobile"]["exact"], True)
        self.assertEqual(reflow["mobile"]["score"], 100)
        self.assertEqual(reflow["score"], 100)
        self.assertIs(reflow["desktop"]["exact"], False)
        self.assertLess(reflow["desktop"]["score"], reflow["mobile"]["score"])
        self.assertGreater(recolor["desktop"]["score"], reflow["desktop"]["score"])
        self.assertGreater(recolor["desktop"]["layout"], reflow["desktop"]["layout"])
        self.assertGreater(reflow["desktop"]["palette"], recolor["desktop"]["palette"])

    def test_duplicate_bytes_do_not_remove_input_overwrite_protection(self):
        self.add_site("c", "feed", "split")
        first = self.manifest.parent / "a/mobile.png"
        original = first.read_bytes()
        self.assertEqual(original, (self.manifest.parent / "c/mobile.png").read_bytes())
        self.grade("json", "--out", first, status=2)
        self.assertEqual(first.read_bytes(), original)

    def test_bundle_reuses_one_report_and_protects_existing_assets(self):
        dest = self.root / "bundle"
        self.grade("json", "--bundle", dest)
        report = json.loads((dest / "scores.json").read_bytes())
        page = ReportHTML()
        page.feed((dest / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(report, json.loads(page.payload))
        self.assertIn("Landing pages", (dest / "review.md").read_text(encoding="utf-8"))
        capture = dest / report["sites"][0]["desktop"]["path"]
        capture.write_bytes(b"unrelated content")
        self.grade("json", "--bundle", dest, status=2)
        self.assertEqual(capture.read_bytes(), b"unrelated content")

    def test_grade_threshold_does_not_hide_a_failed_run(self):
        result = self.grade("json", "--min-score", "80", status=1)
        match = json.loads(result.stdout)["pairs"][0]
        self.assertEqual(match["score"], 100)
        self.assertTrue(match["mobile"]["exact"])

    def test_directory_discovers_pairs_without_manifest(self):
        captures = self.manifest.parent
        (captures / "notes").mkdir()
        report = json.loads(self.grade(target=captures).stdout)
        self.assertCountEqual((s["id"] for s in report["sites"]), ["a", "b"])
        self.assertEqual(len(report["pairs"]), 1)
        for view in SIZES:
            self.assertIs(report["pairs"][0][view]["exact"], True)

    def test_invalid_manifest_entries_fail_the_whole_report(self):
        (self.manifest.parent / "broken.png").write_bytes(b"not a PNG")
        valid = self.sites[-1]
        for change in ({"mobile": "missing.png"}, {"desktop": "broken.png"}, {"id": "a"}):
            with self.subTest(change=change):
                self.sites[-1] = {**valid, **change}
                self.grade(status=2)

    def test_reviews_follow_the_captured_bytes(self):
        reviews = self.root / "reviews.json"
        marks = dict(hierarchy=5, type=4, spacing=3, imagery=2, identity=1,
                     strength="The heading leads.", fix="Enlarge the photograph.")
        pair = dict(a="b", b="a", verdict="revise", reason="Matching hero panels.",
                    fix="Lead B with a product photograph.")
        notes = json.loads(self.grade("rubric").stdout)
        notes["reviewer"] = "Fixture reviewer"
        notes["pairs"].append(pair)
        for site in self.sites:
            for view in SIZES:
                entry = notes["sites"][site["id"]][view]
                data = (self.manifest.parent / site[view]).read_bytes()
                self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())
                self.assertIsNone(entry["hierarchy"])
                entry.update(marks)
        reviews.write_text(json.dumps(notes), encoding="utf-8")
        report = json.loads(self.grade("json", "--reviews", reviews).stdout)
        self.assertEqual(report["reviewer"], notes["reviewer"])
        self.assertEqual(report["pairs"][0]["review"]["verdict"], "revise")
        for site in report["sites"]:
            for view in SIZES:
                self.assertEqual(site[view]["review"], marks)
                self.assertEqual(site[view]["score"], 60)

        screen(SIZES["mobile"], "feed").save(self.manifest.parent / "b/mobile.png")
        result = self.grade("json", "--reviews", reviews, status=2)
        self.assertIn("Stale review for b mobile", result.stderr)

    def test_malformed_reviews(self):
        reviews = self.root / "reviews.json"
        for text in ("{", '{"reviewer": "A", "sites": {}}'):
            with self.subTest(text=text):
                reviews.write_text(text, encoding="utf-8")
                self.grade("json", "--reviews", reviews, status=2)

    def test_html_escapes_names_and_copies_images_relative_to_report(self):
        self.sites[0]["name"] = "</script><script>alert(42)</script>"
        self.sites[0]["desktop"] = "a/A & B #1's.jpg"
        screen(SIZES["desktop"], "feed").save(self.manifest.parent / self.sites[0]["desktop"])
        out = self.root / "reports" / "review.html"
        self.grade("html", "--out", out)
        html = out.read_text(encoding="utf-8")
        self.assertNotIn(self.sites[0]["name"], html)
        self.assertNotIn("__VISUAL_DATA__", html)
        parser = ReportHTML()
        parser.feed(html)
        for link in parser.links:
            url = urlsplit(link)
            self.assertFalse(url.scheme or url.netloc or url.path.startswith("/"), link)
        self.assertIn(r"\u003c/script>", parser.payload)
        sites = {s["id"]: s for s in json.loads(parser.payload)["sites"]}
        for source in self.sites:
            site = sites[source["id"]]
            self.assertEqual(site["name"], source["name"])
            for view in SIZES:
                path = self.manifest.parent / source[view]
                original = path.read_bytes()
                relative = f"images/{hashlib.sha256(original).hexdigest()}{path.suffix}"
                self.assertEqual(site[view]["path"], relative)
                self.assertEqual((out.parent / relative).read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
