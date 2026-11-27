"""Offline checks: python3 profiles/macos/tests/test_witcher_roster.py."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
GUI = ROOT / "profiles/macos/home/.config/herdr-app"
ROSTER = GUI / "mods/agent-roster"
SPEC = importlib.util.spec_from_file_location("witcher_art", ROSTER / "tools/witcher_art.py")
ART = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ART)


def luminance(color):
    values = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return sum((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) * w
               for v, w in zip(values, (.2126, .7152, .0722)))


class WitcherRoster(unittest.TestCase):
    def test_assets_regenerate_without_drift(self):
        # Generate in isolation, never rewrite the source tree during a test.
        with tempfile.TemporaryDirectory() as tmp:
            tools = Path(tmp) / "tools"
            shutil.copytree(ROSTER / "tools", tools, ignore=shutil.ignore_patterns("__pycache__"))
            subprocess.run([sys.executable, "-B", str(tools / "draw-packs.py")], check=True,
                           capture_output=True)
            for generated in (Path(tmp) / "art").glob("*/*.svg"):
                expected = ROSTER / "art" / generated.parent.name / generated.name
                self.assertEqual(generated.read_bytes(), expected.read_bytes(), str(expected))

    def test_medallions_and_status_masks(self):
        silhouettes = set()
        for name, rows in ART.WITCHER["sprites"].items():
            self.assertEqual(len(rows), 48)
            self.assertTrue(all(len(row) == 64 for row in rows))
            self.assertTrue(set("".join(rows)) <= set(ART.PAL) | {"."})
            silhouettes.add(tuple(rows))
            body = ET.parse(ROSTER / f"art/witcher-frontal/{name}.svg").getroot()
            mask = ET.parse(ROSTER / f"art/witcher-frontal/{name}-eye.svg").getroot()
            self.assertEqual(body.attrib["viewBox"], "0 0 64 48")
            self.assertEqual(body.attrib["viewBox"], mask.attrib["viewBox"])
            self.assertEqual((body.attrib["width"], body.attrib["height"]), ("16", "12"))
            pixels = set()
            for rect in mask:
                x, y, w = (int(rect.attrib[key]) for key in ("x", "y", "width"))
                pixels.update((xx, y) for xx in range(x, x + w))
            expected = {(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == "e"}
            self.assertTrue(expected, name)
            self.assertEqual(pixels, expected, name)
        self.assertEqual(len(silhouettes), 5)
        ET.parse(ROSTER / "art/witcher-frontal/emblem.svg")

    def test_reference_provenance_and_framing(self):
        refs = ART.REFERENCES["references"]
        self.assertEqual(set(refs), set(ART.WITCHER["sprites"]))
        packs = (ROSTER / "packs.js").read_text()
        # New asset namespace prevents Herdr reusing the old cached sprites.
        self.assertIn('"the-witcher": "witcher-frontal"', packs)
        self.assertIn("Hand-authored", ART.REFERENCES["method"])
        for name, rows in ART.WITCHER["sprites"].items():
            ref = refs[name]
            self.assertTrue(ref["page"].startswith("https://"))
            self.assertTrue(ref["image"].startswith("https://"))
            self.assertTrue(ref["credit"])
            self.assertEqual(rows, ART.medallion(name))
            occupied = [(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c != "."]
            self.assertTrue(all(1 <= x < 63 and 1 <= y < 47 for x, y in occupied), name)
            eyes = [(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == "e"]
            self.assertTrue(2 <= len(eyes) < len(occupied) * .1, name)
            self.assertTrue(all(y < 45 for x, y in eyes), name)
            self.assertTrue(all(row.count(".") > 0 for row in rows), name)
        self.assertIn("not Letho", refs["viper"]["credit"])

    def test_matching_front_view(self):
        for name in ("cat", "griffin", "viper", "bear"):
            rows = ART.WITCHER["sprites"][name]
            for row in rows:
                # Lighting may differ, but both sides of the head and both eyes
                # have identical geometry: no turned heads or perspective drift.
                self.assertEqual([c != "." for c in row], [c != "." for c in row[::-1]], name)
                self.assertEqual([c == "e" for c in row], [c == "e" for c in row[::-1]], name)
            self.assertTrue(any("e" in row[:32] for row in rows), name)
            self.assertTrue(any("e" in row[32:] for row in rows), name)

    def test_wolf_unchanged(self):
        import hashlib
        expected = {"wolf.svg": "6508f66d85a4152fe7c24d58497fe858346e03f7",
                    "wolf-eye.svg": "371a14b3d6c8fe830c34f5c0aa547c8282389a2a"}
        for file, digest in expected.items():
            self.assertEqual(hashlib.sha1((ROSTER / "art/witcher-frontal" / file).read_bytes()).hexdigest(), digest)

    def test_no_photo_sampling_pipeline(self):
        self.assertFalse((ROSTER / "tools/build-witcher-references.py").exists())
        self.assertFalse(list((ROSTER / "tools/witcher_sources").glob("*.txt")))
        # The renderer is pure authored geometry: only JSON provenance may be read.
        import ast
        tree = ast.parse((ROSTER / "tools/witcher_art.py").read_text())
        modules = {node.module if isinstance(node, ast.ImportFrom) else alias.name
                   for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))
                   for alias in node.names}
        self.assertEqual(modules, {"json", "pathlib"})

    def test_theme_and_layout(self):
        theme = json.loads((GUI / "themes/the-witcher.json").read_text())
        colors = theme["colors"]
        for text in ("muted", "dim", "accent", "working", "blocked", "done"):
            for bg in ("chrome", "surface", "selected"):
                contrast = (luminance(colors[text]) + .05) / (luminance(colors[bg]) + .05)
                self.assertGreaterEqual(contrast, 4.5, (text, bg, contrast))
        self.assertEqual(ART.WITCHER["status"], [colors[k] for k in ("working", "blocked", "done")])
        layout = json.loads((GUI / "layouts/the-witcher.json").read_text())
        self.assertEqual(layout["theme"], "the-witcher")
        self.assertTrue((GUI / layout["background"]["image"]).is_file())
        ET.parse(GUI / layout["preview"])
        self.assertEqual(layout["terminal_opacity"], .65)


if __name__ == "__main__":
    unittest.main()
