"""Module tests for what carries the layout lint: `subjects` in the scene file, the pack limits, `protected_regions(t, size)`, `glyph_only`, `FontSource.faces`, `motion_texts` (D-191 3.3, VK-108)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageFont

from tests.fakes.doubles import FakeFontSource
from vidkit.core import FONT_ROLES, FontSource, Picture, Rect, RoleFontSource, VidkitError
from vidkit.fx import EditorialTitle, ImageLayer, MicroPush, PanTiltReveal, SubtitleLayer, TextLayer
from vidkit.project import JsonNichePackLoader
from vidkit.project.impl.project_video_builder import motion_texts
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.render import MemoryLayerProfiler, MonotonicStopwatch, TimedLayer
from vidkit.scene import FnLayer, Layer


class TestSubjectsInTheSceneFile(unittest.TestCase):
    def _read(self, subjects):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "scenes.json"
            path.write_text(json.dumps({"pictures": {"VA-01": "a.png"}, "subjects": subjects, "scenes": [{"name": "SC-1", "layers": []}]}), encoding="utf-8")
            return SceneFileReader().read(path, "en")

    def test_pixel_boxes_are_read_per_picture(self):
        """VK-108: `subjects` becomes `SceneFileSpec.subjects`: boxes of floats by VA id."""
        self.assertEqual(self._read({"VA-01": [[10, 20, 110, 220], [0, 0, 5, 5]]}).subjects, {"VA-01": ((10.0, 20.0, 110.0, 220.0), (0.0, 0.0, 5.0, 5.0))})

    def test_percentages_wrong_shapes_and_unknown_pictures_are_errors_with_a_fix(self):
        """VK-108: `subjects` takes pixels only; a box that is not four numbers with x0 < x1 and y0 < y1, a VA id not in `pictures`, or a non-object is refused."""
        for bad in ({"VA-01": [["10%", 0, 50, 50]]}, {"VA-01": [[10, 10, 5, 50]]}, {"VA-01": [[1, 2, 3]]}, {"VA-99": [[0, 0, 5, 5]]}, [[0, 0, 5, 5]]):
            with self.subTest(bad), self.assertRaises(VidkitError) as c:
                self._read(bad)
            self.assertIn("subjects", str(c.exception))
            self.assertIn("fix", str(c.exception))


class TestPackLimits(unittest.TestCase):
    def _load(self, lint):
        with tempfile.TemporaryDirectory() as tmp:
            niche = Path(tmp) / "Docs" / "Niches" / "T_test"
            niche.mkdir(parents=True)
            (niche / "pack.json").write_text(json.dumps({"schema": 1, "lint": lint}), encoding="utf-8")
            return JsonNichePackLoader(Path(tmp)).load("T")

    def test_safe_area_and_contrast_are_read_from_the_pack(self):
        """VK-108: `lint.safe_area` and `lint.contrast` come through; left out they are `None` (the rule is off, D-076)."""
        pack = self._load({"safe_area": {"top": 150, "bottom": 300}, "contrast": {"min": 4.5}})
        self.assertEqual((pack.lint.safe_area, pack.lint.contrast), ({"top": 150, "bottom": 300}, {"min": 4.5}))
        self.assertEqual((self._load({}).lint.safe_area, self._load({}).lint.contrast), (None, None))

    def test_unusable_limits_are_refused_naming_the_key(self):
        """VK-108: an unknown side, a negative strip, a missing `min` or a `min` at or below 0 stops the load."""
        for lint in ({"safe_area": {"middle": 5}}, {"safe_area": {"top": -1}}, {"contrast": {}}, {"contrast": {"min": 0}}, {"contrast": {"min": 4.5, "max": 9}}):
            with self.subTest(lint), self.assertRaises(VidkitError) as c:
                self._load(lint)
            self.assertTrue("lint." in str(c.exception) or "contrast" in str(c.exception) or "safe_area" in str(c.exception))


class TestLayerContract(unittest.TestCase):
    PIC = Picture(Image.new("RGBA", (100, 200), (0, 0, 0, 255)), (0, 0, 0))

    def test_the_base_layer_protects_nothing_and_draws_more_than_letters(self):
        """VK-108: the defaults of `Layer`: no protected region, not glyph-only; a `TimedLayer` hands both through."""
        inner = FnLayer(lambda t: None, (0.0, 1.0))
        self.assertEqual((inner.protected_regions(0.0, (10, 10)), inner.glyph_only), ((), False))
        timed = TimedLayer(inner, MonotonicStopwatch(), MemoryLayerProfiler())
        self.assertEqual((timed.protected_regions(0.0, (10, 10)), timed.glyph_only), ((), False))
        image = ImageLayer(self.PIC, (0.0, 1.0), "x", MicroPush(0.0), subjects=(Rect(0, 0, 100, 100),))
        self.assertEqual(TimedLayer(image, MonotonicStopwatch(), MemoryLayerProfiler()).protected_regions(0.0, (100, 200)), (Rect(0.0, 0.0, 100.0, 100.0),))

    def test_text_title_and_subtitle_layers_are_glyph_only(self):
        """VK-108: the three layers that draw only letter strokes say so; a picture layer does not."""
        self.assertTrue(all(layer.glyph_only for layer in (TextLayer("a", (0.0, 1.0)), SubtitleLayer([], (0.0, 1.0)), EditorialTitle("a", (0.0, 1.0)))))
        self.assertFalse(ImageLayer(self.PIC, (0.0, 1.0), "x").glyph_only)

    def test_a_camera_layer_maps_the_subject_through_the_camera(self):
        """VK-108: `PanTiltReveal` gives the subject in frame pixels through `Camera.transform_at(t)`; without subjects it gives none."""
        class Shift:
            def map_rect(self, rect):
                return Rect(rect.x0 + 5, rect.y0 + 5, rect.x1 + 5, rect.y1 + 5)

        class Cam:
            def transform_at(self, t):
                return Shift()
        layer = PanTiltReveal(self.PIC, Cam(), None, "x", (0.0, 1.0), subjects=(Rect(0, 0, 10, 10),))
        self.assertEqual(layer.protected_regions(0.0, (100, 200)), (Rect(5, 5, 15, 15),))
        self.assertEqual(PanTiltReveal(self.PIC, Cam(), None, "x", (0.0, 1.0)).protected_regions(0.0, (100, 200)), ())


class TestFaces(unittest.TestCase):
    def test_a_plain_source_gives_its_regular_and_bold_face(self):
        """VK-108: `FontSource.faces()` defaults to the two faces `load` gives."""
        class Plain(FontSource):
            def load(self, size, bold=False):
                return ImageFont.load_default(size)
        self.assertEqual(len(Plain().faces()), 2)

    def test_a_role_source_gives_the_face_of_every_role_it_can_find(self):
        """VK-108: `RoleFontSource.faces()` has one face per typographic role, and a role with no font file is left out."""
        self.assertEqual(len(FakeFontSource().faces()), len(FONT_ROLES))

        class Partial(RoleFontSource):
            def load_role(self, role, size):
                if role != "sans":
                    raise VidkitError("no such font")
                return ImageFont.load_default(size)
        self.assertEqual(len(Partial().faces()), 1)


class TestMotionTexts(unittest.TestCase):
    def test_every_string_of_the_props_is_collected_once_with_its_va_id(self):
        """VK-108: the strings of `props`, however deep, as `(VA id, text)`; duplicates once; non-objects ignored."""
        got = motion_texts({"VA-9": {"component": "HistoricalMap", "props": {"title": "Map", "stops": [{"name": "Hà Nội"}, {"name": "Map"}], "n": 3}}, "VA-8": "no", "VA-7": {"props": {}}})
        self.assertEqual(got, (("VA-9", "Map"), ("VA-9", "Hà Nội")))


if __name__ == "__main__":
    unittest.main()
