"""Integration tests for `video-frame --compare` on the sample project (D-191 3.4, VK-109)."""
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


class TestVideoFrameCompare(unittest.TestCase):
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
        r = subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(self.proj), "--repo", str(self.root), *args, "--json"], env=self.env, capture_output=True, text=True)
        return r, json.loads(r.stdout)

    def _old_with(self, edit) -> Path:
        data = json.loads((self.proj / "scenes.json").read_text(encoding="utf-8"))
        edit(data)
        old = self.proj / "scenes_old.json"
        old.write_text(json.dumps(data), encoding="utf-8")
        self.addCleanup(old.unlink)
        return old

    def test_a_file_compared_with_itself_gives_zero_everywhere_and_one_sheet_of_two_columns(self):
        """VK-109: the same scene file as old and new: `mean` 0 and `changed` 0 for every second, one `sheet` output, two tiles wide."""
        with tempfile.TemporaryDirectory() as out:
            r, data = self._run("--scene", "SC-1", "--compare", str(self.proj / "scenes.json"), "--scale", "0.25", "--out", out)
            self.assertEqual(r.returncode, 0, data["error"])
            self.assertEqual([o["kind"] for o in data["outputs"]], ["sheet"])
            self.assertTrue(data["frames"])
            self.assertTrue(all(f["diff"] == {"mean": 0.0, "changed": 0.0} for f in data["frames"]))
            with Image.open(data["outputs"][0]["path"]) as sheet:
                self.assertEqual(sheet.width % 2, 0)
                self.assertEqual(sheet.height, len(data["frames"]) * (sheet.height // len(data["frames"])))

    def test_a_change_in_one_scene_changes_only_the_seconds_of_that_scene(self):
        """VK-109: another title in SC-1 of the old file: the second in SC-1 has `changed` above 0, the second in SC-2 has 0."""
        old = self._old_with(lambda d: d["scenes"][0]["title"].update(text="OTHER WORDS"))
        with tempfile.TemporaryDirectory() as out:
            r, data = self._run("--at", "1", "8", "--compare", str(old), "--info", "--no-image", "--out", out)
            self.assertEqual(r.returncode, 0, data["error"])
            first, second = data["frames"]
            self.assertEqual((first["scene"], second["scene"]), ("SC-1", "SC-2"))
            self.assertGreater(first["diff"]["changed"], 0)
            self.assertGreater(first["diff"]["mean"], 0)
            self.assertEqual(second["diff"], {"mean": 0.0, "changed": 0.0})
            self.assertIn("layers", first)                  # the data of --info comes with the diff
            self.assertEqual(list(Path(out).glob("*.png")), [])

    def test_vk150_ratio_camera_matches_pixel_camera_on_real_frames(self):
        """VK-150: image-relative camera coordinates preserve the rendered frames."""
        data = json.loads((self.proj / "scenes.json").read_text(encoding="utf-8"))
        camera = data["scenes"][0]["cameras"]["main"]
        image_dir = json.loads((self.proj / "project.json").read_text())["inputs"]["images"]
        with Image.open(self.proj / image_dir / data["pictures"][camera["picture"]]) as image:
            width, height = image.size
        for key in camera["keys"]:
            key["x"], key["y"], key["w"] = key["x"] / width, key["y"] / height, key["w"] / width
        camera["units"] = "ratio"
        ratio_file = self.proj / "ratio-scene.json"
        ratio_file.write_text(json.dumps(data), encoding="utf-8")
        self.addCleanup(ratio_file.unlink)
        with tempfile.TemporaryDirectory() as out:
            r, result = self._run("--at", "1", "3", "--compare", str(ratio_file), "--scale", "0.25", "--out", out)
            self.assertEqual(r.returncode, 0, result["error"])
            self.assertTrue(all(f["diff"] == {"mean": 0.0, "changed": 0.0} for f in result["frames"]))

    def test_a_long_stretch_makes_pages_of_eight_rows_and_each_second_names_its_page(self):
        """VK-109 (review of 2026-12-01): 20 seconds are 20 rows, so 3 pages of at most 8 rows; `image` of each second is the page it is on."""
        with tempfile.TemporaryDirectory() as out:
            r, data = self._run("--from", "0", "--to", "20", "--every", "1", "--compare", str(self.proj / "scenes.json"), "--scale", "0.1", "--out", out)
            self.assertEqual(r.returncode, 0, data["error"])
            pages = [o["path"] for o in data["outputs"] if o["kind"] == "sheet"]
            self.assertEqual(len(pages), 3)
            self.assertEqual([f["image"] for f in data["frames"]], [pages[k // 8] for k in range(20)])

    def test_compare_with_scenes_or_sheet_or_a_missing_file_is_an_error_with_a_fix(self):
        """VK-109: `--compare` with `--scenes`, with `--sheet`, or naming a file that is not there stops with exit 1 and a fix."""
        scenes = str(self.proj / "scenes.json")
        for args in (("--at", "1", "--compare", scenes, "--scenes", scenes), ("--at", "1", "--compare", scenes, "--sheet"), ("--at", "1", "--compare", str(self.proj / "nope.json"))):
            r, data = self._run(*args)
            self.assertEqual(r.returncode, 1, args)
            self.assertTrue(data["error"]["fix"], args)


if __name__ == "__main__":
    unittest.main()
