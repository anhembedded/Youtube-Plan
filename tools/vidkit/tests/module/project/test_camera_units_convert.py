"""Module tests for `video-scenes-units` and the mixed-unit lint (VK-150, D-205 section 3.2)."""
from __future__ import annotations

import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

from PIL import Image

from vidkit.project.impl.camera_units import convert_cameras, mixed_camera_units, picture_size_after_crop
from vidkit.project.impl.video_scenes_units_cli import run_video_scenes_units

CAM = {"picture": "VA-01", "keys": [{"t": 0, "x": 1000, "y": 500, "w": 1500}, {"t": "end", "x": 700, "y": 300, "w": 900}]}


class TestCameraUnitsConvert(unittest.TestCase):
    def test_vk150_pixels_become_ratios_and_come_back(self):
        scenes = [{"name": "SC-1", "cameras": {"c": json.loads(json.dumps(CAM))}}]
        done, kept, err = convert_cameras(scenes, lambda va: (2000, 1000))
        cam = scenes[0]["cameras"]["c"]
        self.assertEqual((done, kept, cam["units"], cam["keys"][0]["x"], cam["keys"][1]["t"]), (1, [], "ratio", 0.5, "end"))
        self.assertLess(err, 1e-6)

    def test_vk150_ratio_is_taken_after_the_crop(self):
        self.assertEqual(picture_size_after_crop((2000, 1000), {"crop": [0.25, 0, 0.75, 0.5]}), (1000, 500))
        self.assertEqual(picture_size_after_crop((2000, 1000), None), (2000, 1000))

    def test_vk150_cameras_that_cannot_be_proven_stay_in_pixels(self):
        curve = {**CAM, "ease": "curve"}
        scenes = [{"name": "A", "cameras": {"curve": curve, "gone": {**CAM, "picture": "VA-9"}}}]
        done, kept, _ = convert_cameras(scenes, lambda va: (2000, 1000) if va == "VA-01" else None)
        self.assertEqual((done, len(kept)), (0, 2))
        self.assertNotIn("units", scenes[0]["cameras"]["curve"])

    def test_vk150_localized_values_stay_in_pixels_without_crashing(self):
        """EPIC-039G: VP-003/VP-004 hold `$lang` objects in camera keys; the converter kept crashing on them (TypeError)."""
        cam = {"picture": {"$lang": {"en": "VA-01"}}, "keys": [{"t": 0, "x": {"$lang": {"en": 1}}, "y": 5, "w": 10}]}
        cam2 = {"picture": "VA-01", "keys": [{"t": 0, "x": {"$lang": {"en": 1}}, "y": 5, "w": 10}]}
        scenes = [{"name": "A", "cameras": {"a": cam, "b": cam2}}]
        done, kept, _ = convert_cameras(scenes, lambda va: (100, 100))
        self.assertEqual((done, len(kept)), (0, 2))

    def test_vk150_mixed_units_are_reported_once(self):
        scenes = [{"cameras": {"a": {"units": "ratio"}}}, {"cameras": {"b": {}}}]
        self.assertEqual(len(mixed_camera_units(scenes, "f")), 1)
        self.assertEqual(mixed_camera_units(scenes[:1], "f"), [])

    def test_vk150_command_reports_writes_and_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "images").mkdir()
            Image.new("RGB", (2000, 1000)).save(folder / "images" / "a.png")
            (folder / "project.json").write_text("{}", encoding="utf-8")
            scenes = folder / "scenes.json"
            scenes.write_text(json.dumps({"pictures": {"VA-01": "a.png"}, "scenes": [{"name": "SC-1", "cameras": {"c": CAM}}]}), encoding="utf-8")
            args = lambda **kw: Namespace(folder=folder, write=kw.get("write", False), check=kw.get("check", False), json=False)
            self.assertEqual(run_video_scenes_units(args(check=True)), 1)          # pixels left, nothing written
            self.assertIn('"x": 1000', scenes.read_text(encoding="utf-8"))
            self.assertEqual(run_video_scenes_units(args(write=True, check=True)), 0)
            data = json.loads(scenes.read_text(encoding="utf-8"))
            self.assertEqual((data["scenes"][0]["cameras"]["c"]["units"], data["scenes"][0]["cameras"]["c"]["keys"][0]["x"]), ("ratio", 0.5))
            self.assertTrue((folder / "scenes.json.before-units").exists())


class TestRegressionReviewCrashes(unittest.TestCase):
    """EPIC-039I review of E: an unhashable `units`, a NaN key and an odd `crop` crashed or slipped through (D-205 section 3.2)."""

    def test_regression_unhashable_units_does_not_crash_the_lint(self):
        """An unhashable `units` crashed the lint (independent review of EPIC-039 E, 2026-12-03)."""
        self.assertEqual(mixed_camera_units([{"name": "S", "cameras": {"a": {"units": ["ratio"]}}}], "f"), [])

    def test_regression_mixed_lint_names_the_pixel_camera(self):
        """The warning names the pixel camera (independent review of EPIC-039 E, 2026-12-03)."""
        diags = mixed_camera_units([{"name": "S", "cameras": {"a": {"units": "ratio"}, "b": {}}}], "f")
        self.assertEqual(len(diags), 1)
        self.assertIn("'b'", diags[0].message)

    def test_regression_nan_key_is_kept_in_pixels(self):
        """A NaN key is refused by the proof (independent review of EPIC-039 E, 2026-12-03)."""
        scenes = [{"name": "A", "cameras": {"c": {"picture": "V", "keys": [{"t": 0, "x": float("nan"), "y": 1, "w": 2}]}}}]
        done, kept, _ = convert_cameras(scenes, lambda va: (10, 10))
        self.assertEqual((done, len(kept)), (0, 1))
        self.assertNotIn("units", scenes[0]["cameras"]["c"])

    def test_regression_odd_crop_keeps_pixels(self):
        """An odd crop keeps pixels (independent review of EPIC-039 E, 2026-12-03)."""
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "images").mkdir()
            Image.new("RGB", (20, 10)).save(folder / "images" / "a.png")
            (folder / "project.json").write_text("{}", encoding="utf-8")
            data = {"pictures": {"VA-01": "a.png"}, "picture_tones": {"VA-01": {"crop": "oops"}}, "scenes": [{"name": "S", "cameras": {"c": json.loads(json.dumps(CAM))}}]}
            (folder / "scenes.json").write_text(json.dumps(data), encoding="utf-8")
            code = run_video_scenes_units(Namespace(folder=folder, write=True, check=True, json=False))
            self.assertEqual(code, 1)          # nothing could be proven: the camera stays in pixels and `--check` says so
            self.assertNotIn("units", json.loads((folder / "scenes.json").read_text(encoding="utf-8"))["scenes"][0]["cameras"]["c"])


if __name__ == "__main__":
    unittest.main()
