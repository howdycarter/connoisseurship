"""Verify the illustrated examples remain readable without the site scripts."""
import json
from pathlib import Path
import re
import sys
import unittest
from xml.etree import ElementTree

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import guide_plates


class PlateTests(unittest.TestCase):
    def test_gallery_illustrations(self):
        gallery = (TOOLS.parent / "examples/gallery.json").read_text(encoding="utf-8")
        examples = json.loads(gallery)
        self.assertEqual(set(guide_plates.PLATES), {entry["chapter"] for entry in examples})
        for entry in examples:
            with self.subTest(chapter=entry["chapter"]):
                markup = guide_plates.render_plate(entry["chapter"], entry["id"])
                figure = ElementTree.fromstring(markup)
                self.assertEqual(figure.find("figcaption/a").get("href"), "#example-" + entry["id"])
                svg = figure.find("{*}svg")
                self.assertEqual(svg.get("role"), "img")
                self.assertTrue(svg.get("aria-label"))
                self.assertTrue(svg.get("viewBox"))
                # A fill in a closed chapter must never depend on a different chapter being open.
                local_ids = {node.get("id") for node in svg.iter() if node.get("id")}
                self.assertEqual(local_ids, set(re.findall(r"url\(#([^)]+)\)", markup)))
