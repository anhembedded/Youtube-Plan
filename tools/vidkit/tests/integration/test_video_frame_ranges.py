"""Integration tests for the stretch, scene, join, scale and sheet options of `video-frame` (D-191 3.1, VK-106)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
SAMPLE_PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


class TestVideoFrameRanges(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls._tmp.name) / "sample"
        shutil.copytree(SAMPLE, cls.root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        cls.env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(cls.root / "prepare.py")], check=True, env=cls.env, capture_output=True)
        cls.proj = cls.root / SAMPLE_PROJECT
        subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", str(cls.proj), "--repo", str(cls.root)], check=True, env=cls.env, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def _run(self, *args: str):
        return subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(self.proj), "--repo", str(self.root), *args], env=self.env, capture_output=True, text=True)

    def test_a_stretch_as_one_scaled_sheet(self):
        """VK-106: 10 s every 0.5 s with `--sheet --scale 0.5` is one sheet, one `sheet` output, tiles of even width."""
        with tempfile.TemporaryDirectory() as out:
            r = self._run("--from", "0", "--to", "10", "--every", "0.5", "--sheet", "--scale", "0.5", "--out", out, "--json")
            self.assertEqual(r.returncode, 0, r.stderr)
            data = json.loads(r.stdout)
            self.assertEqual([o["kind"] for o in data["outputs"]], ["sheet"])
            with Image.open(data["outputs"][0]["path"]) as sheet:
                self.assertEqual(sheet.width % 2, 0)
                self.assertGreater(sheet.height, sheet.width)

    def test_scene_writes_the_default_three_frames_and_join_the_count_asked(self):
        """VK-106: `--scene SC-2` writes exactly three PNGs; `--join SC-1 --count 3` exactly three in a folder of its own."""
        with tempfile.TemporaryDirectory() as o1, tempfile.TemporaryDirectory() as o2:
            self.assertEqual(self._run("--scene", "SC-2", "--out", o1).returncode, 0)
            self.assertEqual(len(list(Path(o1).glob("t*.png"))), 3)
            self.assertEqual(self._run("--join", "SC-1", "--count", "3", "--out", o2).returncode, 0)
            self.assertEqual(len(list(Path(o2).glob("t*.png"))), 3)

    def test_join_sheet_is_one_row_of_its_tiles(self):
        """VK-106: `--join SC-1 --count 3 --sheet` is one row: three tiles wide, one tile and a label strip high."""
        with tempfile.TemporaryDirectory() as out, tempfile.TemporaryDirectory() as out2:
            data = json.loads(self._run("--join", "SC-1", "--count", "3", "--sheet", "--scale", "0.25", "--out", out, "--json").stdout)
            full = json.loads(self._run("--at", "1", "--scale", "0.25", "--out", out2, "--json").stdout)
            with Image.open(data["outputs"][0]["path"]) as sheet, Image.open(full["outputs"][0]["path"]) as one:
                self.assertEqual((sheet.width, sheet.height), (3 * one.width, one.height + 18))

    def test_scale_outside_zero_to_one_is_an_error_with_a_fix(self):
        """VK-106: `--scale` 0 and 1.5 stop with exit 1 and a fix."""
        for value in ("0", "1.5"):
            r = self._run("--at", "1", "--scale", value, "--json")
            self.assertEqual(r.returncode, 1)
            self.assertTrue(json.loads(r.stdout)["error"]["fix"])

    def test_at_has_no_frame_limit(self):
        """VK-106: more seconds than `--max-frames` given with `--at` still draw (the old command had no limit)."""
        with tempfile.TemporaryDirectory() as out:
            seconds = [str(round(i * 0.1, 1)) for i in range(61)]
            self.assertEqual(self._run("--at", *seconds, "--scale", "0.1", "--out", out).returncode, 0)
            self.assertEqual(len(list(Path(out).glob("t*.png"))), 61)

    def test_join_of_the_last_scene_is_an_error_with_a_fix(self):
        """VK-106: no join after the last scene."""
        r = self._run("--join", "SC-3", "--json")
        data = json.loads(r.stdout)
        self.assertEqual((r.returncode, data["status"]), (1, "error"))
        self.assertTrue(data["error"]["fix"])

    def test_more_than_the_limit_is_an_error_with_a_fix_and_draws_nothing(self):
        """VK-106: 200 frames over the limit of 60 stop with exit 1 and a fix."""
        with tempfile.TemporaryDirectory() as out:
            r = self._run("--from", "0", "--to", "20", "--every", "0.1", "--out", out, "--json")
            self.assertEqual(r.returncode, 1)
            self.assertTrue(json.loads(r.stdout)["error"]["fix"])
            self.assertEqual(list(Path(out).glob("*.png")), [])

    def test_at_still_writes_one_full_size_png_per_second(self):
        """VK-106: without the new flags `--at` behaves as before: files named by the second."""
        with tempfile.TemporaryDirectory() as out:
            self.assertEqual(self._run("--at", "1.0", "--out", out).returncode, 0)
            self.assertTrue((Path(out) / "t0001.000.png").is_file())


if __name__ == "__main__":
    unittest.main()
