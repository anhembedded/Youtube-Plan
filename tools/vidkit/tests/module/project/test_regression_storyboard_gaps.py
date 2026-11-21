"""Reproductions from the AMN-13 long/en vidkit review of a7704148 (2026-11-21)."""
import unittest
from hashlib import sha256

from tests.fakes.doubles import make_ctx
from tests.module.project.test_column_layout_keys import SPLIT, scope
from vidkit.core import Composition, PillowCanvas, VidkitError
from vidkit.fx import GlassMapStyle, MapPlate, ObjectCaption, SourceLineLayer
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
from vidkit.project.impl.scene_file_reader import parse_layer_spec
from vidkit.project.models.scene_model import SceneSpec
from vidkit.qa import SourceLineRule
from vidkit.scene import LayeredScene


class TestStoryboardGaps(unittest.TestCase):
    def layers(self, *entries):
        builder = ProjectSceneBuilder(None, standard_layer_registry(), None, None, None, None, None)
        return tuple(builder._entry_layers(SceneSpec("SC-4", layers=tuple(map(parse_layer_spec, entries))), scope()))

    def test_regression_split_source_separator_vk16(self):
        """AMN-13 S51, 2026-11-21: separators within credits do not split the credit across both halves."""
        lines = self.layers({**SPLIT, "layout": "columns", "sources": ["National Archives | RG 38", "NSA p. 207"]})
        self.assertEqual([line.text for line in lines[1:]], ["National Archives | RG 38", "NSA p. 207"])
        scene = LayeredScene("SC-4", Composition(320, 180, 30, 6), lines)
        self.assertEqual(SourceLineRule().check(scene), [])
        pair = self.layers({**SPLIT, "layout": "columns", "sources": ["NARA", "NARA"]})
        half = LayeredScene("SC-4", Composition(320, 180, 30, 6), pair[:2])
        self.assertEqual(len(SourceLineRule().check(half)), 1)

    def test_regression_night_grade_source_vk81(self):
        """AMN-13 S29, 2026-11-21: FX-26 leaves a picture's automatic source line legible."""
        layers = self.layers({"fx": "FX-01", "picture": "A", "source": "NHHC", "source_y": .12},
                             {"fx": "FX-26", "darken": 1})
        frame = LayeredScene("SC-4", Composition(320, 180, 30, 6), layers).frame(2, make_ctx())
        self.assertGreater(frame.convert("RGB").getextrema()[0][1], 100)
        replace = {"fx": "FX-01", "picture": "B", "source": "Archive B", "source_y": .12}
        layered = self.layers({"fx": "FX-01", "picture": "A", "source": "Archive A"}, replace)
        self.assertEqual([layer.kind.value for layer in layered], ["image", "source_line", "image", "source_line"])
        with self.assertRaises(VidkitError):
            self.layers(replace, {"fx": "FX-27"}, {"fx": "FX-26"})

    def test_regression_invalid_flash_and_grid_vk81(self):
        """AMN-13 S35/S53, 2026-11-21: lint-time validation catches a false disclaimer and impossible grid."""
        for entry in ({"fx": "FX-25", "bursts": [2], "horizon": .58, "label": None},
                      {"fx": "FX-28", "grow": -1}, {"fx": "FX-28", "gap": 1.2}):
            with self.subTest(entry=entry), self.assertRaises(VidkitError):
                self.layers(entry)
        with self.assertRaises(VidkitError):
            self.layers({"fx": "FX-25", "bursts": [2], "horizon": .58}, {"fx": "FX-26"})
        grid, = self.layers({"fx": "FX-28", "grow": 0})
        grid.draw(PillowCanvas((320, 180), (0, 0, 0)), 1.0, make_ctx())

    def test_regression_glass_descent_vk72(self):
        """AMN-13 S01, 2026-11-21: filled glass can tilt while covering all four corners."""
        def frame(tilt):
            plate = MapPlate((0, 12), (104, 112, 15.5, 22.5), style=GlassMapStyle(), fill=True,
                             descend_from=(88, 128, -8, 32), tilt=tilt)
            canvas = PillowCanvas((480, 270), (255, 0, 255))
            plate.draw(canvas, 6, make_ctx())
            return canvas.image
        tilted = frame(True)
        self.assertNotEqual(sha256(tilted.tobytes()).digest(), sha256(frame(False).tobytes()).digest())
        for xy in ((0, 0), (479, 0), (0, 269), (479, 269)):
            self.assertNotEqual(tilted.getpixel(xy)[:3], (255, 0, 255))

    def test_regression_timed_zone_and_horizontal_cursor_vk72_vk81(self):
        """AMN-13 S74 and S42, 2026-11-21: a zone changes at its cue; the cursor moves horizontally."""
        size, ctx = (480, 270), make_ctx()
        plate, timeline = self.layers(
            {"fx": "FX-08", "window": [104, 112, 15.5, 22.5],
             "zones": [{"lon": 106.6, "lat": 19.9, "radius_km": 70, "colour": [20, 90, 180], "start": 2}]},
            {"fx": "FX-15", "entries": [["Aug 4", "One"], ["Aug 5", "Two"]], "orientation": "horizontal", "cursor": [1, 4]})
        with self.assertRaises(VidkitError):
            self.layers({"fx": "FX-15", "entries": [["Aug 4", "One"], ["Aug 5", "Two"]], "cursor": None})
        x, y = map(round, plate.point_xy(size, 106.6, 19.9))
        early, late = (PillowCanvas(size, (0, 0, 0)) for _ in range(2))
        plate.draw(early, 1.8, ctx)
        plate.draw(late, 2.2, ctx)
        r0, _, b0 = early.image.getpixel((x, y))[:3]
        r1, _, b1 = late.image.getpixel((x, y))[:3]
        self.assertGreater(b1 - r1, b0 - r0 + 20)
        for at, side in ((1.0, .28), (4.0, .72)):
            canvas = PillowCanvas(size, (0, 0, 0))
            timeline.draw(canvas, at, ctx)
            self.assertEqual(canvas.image.getpixel((round(size[0] * side), round(size[1] * .42)))[:3], ctx.theme.text)

    def test_regression_text_bounds_vk16_vk74(self):
        """AMN-13 S51 and S59, 2026-11-21: long credit and short caption rule stay inside their bounds."""
        size, ctx = (1920, 1080), make_ctx()
        credit = SourceLineLayer("National Archives and Records Administration " * 6, (0, 5), 30, .85, "left")
        caption = ObjectCaption("A", (0, 5), at=(0, .4), align="center")
        self.assertGreaterEqual(credit.bounds(1, ctx, size).x0, 0)
        self.assertLessEqual(credit.bounds(1, ctx, size).x1, 960)
        self.assertGreaterEqual(caption.bounds(1, ctx, size).x0, ctx.theme.safe_left * size[0] / ctx.theme.reference_width)
