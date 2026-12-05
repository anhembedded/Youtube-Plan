"""Integration tests for `video-frame --info` and `--no-image` on the sample project (D-191 3.2, VK-107)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
SAMPLE_PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


class TestVideoFrameInfo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls._tmp.name) / "sample"
        shutil.copytree(SAMPLE, cls.root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        cls.env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(cls.root / "prepare.py")], check=True, env=cls.env, capture_output=True)
        cls.proj = cls.root / SAMPLE_PROJECT

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def _run(self, *args: str, proj: Path | None = None):
        return subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(proj or self.proj), "--repo", str(self.root), *args], env=self.env, capture_output=True, text=True)

    def test_info_without_images_writes_no_png_and_gives_layers_boxes_and_pointers(self):
        """VK-107: `--at 2 --info --no-image --json` has a `frames` key with the layers, their boxes, the subtitle, and writes no PNG."""
        with tempfile.TemporaryDirectory() as out:
            r = self._run("--at", "2", "--info", "--no-image", "--out", out, "--json")
            self.assertEqual(r.returncode, 0, r.stderr)
            data = json.loads(r.stdout)
            self.assertEqual(list(Path(out).glob("*.png")), [])
            self.assertEqual(data["outputs"], [])
            (frame,) = data["frames"]
            self.assertEqual((frame["second"], frame["scene"], frame["image"]), (2.0, "SC-1", None))
            self.assertIn("FX-07", {layer["fx"] for layer in frame["layers"]})
            self.assertTrue(any(layer["box"] and len(layer["box"]) == 4 for layer in frame["layers"]))
            self.assertEqual(frame["subtitle"]["burned"], True)

    def test_info_with_images_names_the_picture_of_each_second(self):
        """VK-107: without `--no-image` the PNG is drawn and `image` names it."""
        with tempfile.TemporaryDirectory() as out:
            data = json.loads(self._run("--at", "1", "3", "--info", "--out", out, "--json").stdout)
            self.assertEqual(len(list(Path(out).glob("t*.png"))), 2)
            self.assertTrue(all(f["image"] and Path(f["image"]).is_file() for f in data["frames"]))

    def test_a_sheet_with_info_names_the_sheet_in_image(self):
        """VK-107 (review of 2026-12-01): with `--sheet --info` the `image` of each second is the sheet, not `null`."""
        with tempfile.TemporaryDirectory() as out:
            data = json.loads(self._run("--at", "1", "3", "--sheet", "--scale", "0.25", "--info", "--out", out, "--json").stdout)
            sheet = data["outputs"][0]["path"]
            self.assertEqual([f["image"] for f in data["frames"]], [sheet, sheet])

    def test_text_form_has_a_line_for_each_layer(self):
        """VK-107: without `--json` the layers are lines of text."""
        r = self._run("--at", "2", "--info", "--no-image")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("2.000s SC-1", r.stdout + r.stderr)
        self.assertIn("FX-07", r.stdout + r.stderr)

    def test_no_image_alone_or_with_sheet_is_an_error_with_a_fix(self):
        """VK-107: `--no-image` without `--info` draws nothing and is refused, and so is `--sheet --no-image`."""
        for args in (("--at", "1", "--no-image"), ("--at", "1", "--info", "--no-image", "--sheet")):
            r = self._run(*args, "--json")
            self.assertEqual(r.returncode, 1)
            self.assertTrue(json.loads(r.stdout)["error"]["fix"])


if __name__ == "__main__":
    unittest.main()
