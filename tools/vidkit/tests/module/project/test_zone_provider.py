"""Module tests for the safe zone of a niche pack as rectangles of the frame, and its keys in `pack.json` (VK-182)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import Theme, VidkitError
from vidkit.project import JsonNichePackLoader, NichePack, PackZoneProvider
from vidkit.project.models.niche_pack import LintSettings

SHORT, LONG = (1080, 1920), (1920, 1080)


def _pack(**lint) -> NichePack:
    return NichePack("N", lint=LintSettings(**lint), theme=Theme(reference_width=1920))


class TestPackZoneProvider(unittest.TestCase):
    def test_vk182_the_d234_numbers_of_amn13_make_the_two_strips_of_a_short(self):
        """VK-182: D-234 (15% top, 26% bottom of a Short) is 288 and 499 pixels of a 1080x1920 frame."""
        got = PackZoneProvider().zones(_pack(safe_zone={"portrait": {"top": 512, "bottom": 887}}), SHORT)
        self.assertEqual(got, ((0, 0, 1080, 288), (0, 1421, 1080, 499)))

    def test_vk182_a_draft_scale_scales_the_strips_with_the_frame(self):
        """VK-182: on a frame of half the size the strips are half as thick, not the Short's pixels."""
        got = PackZoneProvider().zones(_pack(safe_zone={"portrait": {"top": 512, "bottom": 887}}), (540, 960))
        self.assertEqual(got, ((0, 0, 540, 144), (0, 711, 540, 249)))

    def test_vk182_one_set_of_strips_serves_both_orientations(self):
        """VK-182: a flat `safe_zone` is the same for a Short and a long video."""
        pack = _pack(safe_zone={"top": 100})
        self.assertEqual((PackZoneProvider().zones(pack, SHORT)[0][3], PackZoneProvider().zones(pack, LONG)[0][3]), (56, 100))

    def test_vk182_safe_area_is_the_fallback_when_there_is_no_safe_zone(self):
        """VK-182: a pack with only `lint.safe_area` draws that."""
        self.assertEqual(PackZoneProvider().zones(_pack(safe_area={"top": 192}), SHORT), ((0, 0, 1080, 108),))

    def test_vk182_a_missing_orientation_or_a_missing_zone_is_an_error_with_a_fix(self):
        """VK-182: the 16:9 numbers are unknown (D-234 gives none); the tool never guesses them."""
        fixes = []
        for pack, frame in ((_pack(safe_zone={"portrait": {"top": 5}}), LONG), (_pack(), SHORT)):
            with self.assertRaises(VidkitError) as caught:
                PackZoneProvider().zones(pack, frame)
            fixes.append(caught.exception.fix)
        self.assertIn("landscape", fixes[0])
        self.assertIn("lint.safe_zone", fixes[1])


class TestZoneClipping(unittest.TestCase):
    def test_vk182_a_strip_is_clipped_to_the_frame_and_a_hair_thin_one_is_dropped(self):
        """VK-182: a strip wider than the frame is cut to it, one under half a pixel is left out (ffmpeg drawbox reads 0 as the whole edge)."""
        got = PackZoneProvider().zones(_pack(safe_zone={"top": 0.5, "bottom": 5000}), SHORT)
        self.assertEqual(got, ((0, 0, 1080, 1920),))


class TestPackKey(unittest.TestCase):
    def _load(self, lint: dict) -> NichePack:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "Docs" / "Niches" / "N_x"
            folder.mkdir(parents=True)
            (folder / "pack.json").write_text(json.dumps({"schema": 1, "name": "N", "lint": lint}), encoding="utf-8")
            return JsonNichePackLoader(Path(tmp)).load("N")

    def test_vk182_the_loader_reads_both_shapes(self):
        """VK-182: `lint.safe_zone` is one set of strips or one set for each orientation."""
        self.assertEqual(self._load({"safe_zone": {"portrait": {"top": 512}}}).lint.safe_zone, {"portrait": {"top": 512}})
        self.assertEqual(self._load({"safe_zone": {"top": 5}}).lint.safe_zone, {"top": 5})

    def test_vk182_a_wrong_key_or_a_negative_number_is_refused_with_a_fix(self):
        """VK-182: unknown sides, a mix of the two shapes and negative numbers all stop the load."""
        for bad in ({"middle": 5}, {"top": 5, "portrait": {}}, {"top": -1}, {"portrait": {"top": -1}}, {"portrait": {"centre": 1}}, {"portrait": {"top": "a"}}, {"portrait": {"top": None}}, {"top": True}):
            with self.assertRaises(VidkitError, msg=bad) as caught:
                self._load({"safe_zone": bad})
            self.assertTrue(caught.exception.fix)


if __name__ == "__main__":
    unittest.main()
