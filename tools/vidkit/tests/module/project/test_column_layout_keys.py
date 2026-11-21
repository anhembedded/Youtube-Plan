"""Module tests: the scene-file keys of the side-by-side layout, the marks inside FX-06, the placed caption and the placed source line (VK-58, VK-69, VK-74, VK-16; AMN-13 long/en, 2026-11-21)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import make_picture
from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.fx import InfoCard, ObjectCaption, SourceLineLayer, SplitCompare
from vidkit.project.impl.caption_factories import ObjectCaptionFactory
from vidkit.project.impl.card_factory import CardFactory
from vidkit.project.impl.entry_source_lines import entry_source, entry_source_lines
from vidkit.project.impl.layer_factories import SplitFactory
from vidkit.project.impl.scene_file_reader import SceneFileReader, parse_layer_spec
from vidkit.project.models.video_build import SceneScope
from vidkit.qa import SourceLineRule
from vidkit.scene import LayeredScene
from vidkit.core import Composition


class Seconds:
    def at(self, scene, moment):
        return float(moment) if not isinstance(moment, str) else 4.0


def scope(source="") -> SceneScope:
    cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep())
    camera = cameras.build([CameraKey(0.0, CameraBox(32, 32, 40))], (64, 64), (90, 160))
    return SceneScope("SC-4", source, 6.0, (90, 160), {"A": make_picture(), "B": make_picture()}, {"main": camera}, PaddedLanczosSampler(), PillowFrameBlender(), cameras, Seconds())


SPLIT = {"fx": "FX-06", "pictures": ["A", "B"], "boxes": [[10, 10, 50, 50], [20, 20, 60, 60]]}


class TestSplitKeys(unittest.TestCase):
    def test_vk_58_layout_and_marks_reach_the_effect(self):
        """VK-58: `layout` and `marks` (each with `on`, `box`, `start`, `kind`) of an FX-06 entry reach the effect; an entry without them keeps the rows layout."""
        plain = SplitFactory().make(SPLIT, scope())
        tuned = SplitFactory().make({**SPLIT, "layout": "columns", "marks": [{"on": 1, "box": [20, 20, 60, 40], "start": 2.0, "kind": "highlight"}]}, scope())
        self.assertEqual((plain._layout, plain._marks), ("rows", ()))
        self.assertEqual(tuned._layout, "columns")
        (on, mark), = tuned._marks
        self.assertEqual((on, mark.start, mark.kind), (1, 2.0, "highlight"))

    def test_vk_58_a_mark_without_on_names_the_scene(self):
        """VK-58: a mark with no `on` is a VidkitError that names the scene and the fix."""
        with self.assertRaises(VidkitError) as cm:
            SplitFactory().make({**SPLIT, "marks": [{"box": [20, 20, 60, 40], "start": 1}]}, scope())
        self.assertIn("SC-4", str(cm.exception))
        self.assertIn("fix:", str(cm.exception))

    def test_vk_58_a_bad_layout_names_the_scene(self):
        """VK-58: an unknown layout is a VidkitError from the effect."""
        with self.assertRaises(VidkitError):
            SplitFactory().make({**SPLIT, "layout": "diagonal"}, scope())


class TestCardAndCaptionKeys(unittest.TestCase):
    def test_vk_69_column_reaches_the_card(self):
        """VK-69: `column` of an FX-07 entry puts the card in that column of the frame."""
        card = CardFactory(InfoCard).make({"fx": "FX-07", "lines": ["A"], "column": "right"}, scope())
        self.assertEqual(type(card._painter).__name__, "ColumnCardPainter")
        self.assertEqual(type(CardFactory(InfoCard).make({"fx": "FX-07", "lines": ["A"]}, scope())._painter).__name__, "PanelCardPainter")

    def test_vk_74_at_align_and_size_reach_the_caption(self):
        """VK-74: `at`, `align` and `size` of an FX-22 entry reach the caption."""
        caption = ObjectCaptionFactory().make({"fx": "FX-22", "name": "Maddox", "at": [0.4, 0.5], "align": "right", "size": 80}, scope())
        self.assertIsInstance(caption, ObjectCaption)
        self.assertEqual((caption._at, caption._align, caption._size), ((0.4, 0.5), "right", 80))

    def test_vk_58_the_reader_knows_the_new_keys_and_still_catches_typos(self):
        """VK-58: `layout`, `marks`, `sources`, `column`, `at`, `source_y` and `source_column` give no warning when read from a scene file; a misspelt `colum` is reported with a hint."""
        entries = [{**SPLIT, "layout": "columns", "sources": ["A", "B"], "marks": [{"on": 0, "box": [1, 1, 5, 5]}]}, {"fx": "FX-07", "lines": ["x"], "column": "left", "source": "S", "source_column": "left", "source_y": 0.9},
                   {"fx": "FX-22", "name": "n", "at": [0.5, 0.5], "align": "right", "size": 70}]
        warned = self.read({"pictures": {}, "scenes": [{"name": "SC-1", "source_y": 0.9, "source_column": "left", "layers": entries}]})
        self.assertEqual([m for m in warned if "unknown key" in m], [])
        typo = self.read({"pictures": {}, "scenes": [{"name": "SC-1", "layers": [{"fx": "FX-07", "lines": ["x"], "colum": "left"}]}]})
        self.assertTrue(any("colum" in m and "column" in m for m in typo), typo)

    def test_vk_16_a_scene_reads_its_source_y(self):
        """VK-16: `source_y` and `source_column` of a scene are read into its spec."""
        scenes = self.spec({"pictures": {}, "scenes": [{"name": "SC-1", "source_y": 0.9, "source_column": "right", "layers": []}]}).scenes
        self.assertEqual((scenes[0].source_y, scenes[0].source_column), (0.9, "right"))

    @staticmethod
    def spec(data: dict):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(data, f)
            path = Path(f.name)
        try:
            return SceneFileReader().read(path, "en")
        finally:
            path.unlink()

    def read(self, data: dict) -> list[str]:
        """The warnings of reading `data` as a scene file."""
        from tests.fakes.doubles import RecordingReporter
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(data, f)
            path = Path(f.name)
        reporter = RecordingReporter()
        try:
            SceneFileReader().read(path, "en", reporter)
        finally:
            path.unlink()
        return [str(x) for x in reporter.warns + reporter.errors + reporter.infos]


class TestSourceLinesOfAnEntry(unittest.TestCase):
    def entry(self, **kw):
        return parse_layer_spec({"fx": "FX-07", "lines": ["x"], **kw})

    def test_vk_16_an_entry_source_is_one_line_placed_by_source_y_and_source_column(self):
        """VK-16: `source_y` and `source_column` of an entry place its own source line."""
        entry = self.entry(source="National Archives", source_y=0.9, source_column="left")
        layer = CardFactory(InfoCard).make(entry, scope())
        (line,) = entry_source_lines(entry, layer, scope())
        self.assertIsInstance(line, SourceLineLayer)
        self.assertEqual((line._y, line._column), (0.9, (0.0, 0.5)))

    def test_vk_16_two_sources_make_a_line_in_each_column_and_a_joined_source(self):
        """VK-16: `sources` ["A", "B"] gives a left line "A" and a right line "B", and the entry's source for the lint is "A | B"."""
        entry = parse_layer_spec({**SPLIT, "layout": "columns", "sources": ["A", "B"]})
        layer = SplitFactory().make(entry, scope("A | B"))
        lines = entry_source_lines(entry, layer, scope())
        self.assertEqual([(x.text, x._column) for x in lines], [("A", (0.0, 0.5)), ("B", (0.5, 1.0))])
        self.assertEqual(entry_source(entry, scope()), "A | B")

    def test_vk_16_bad_sources_are_a_vidkit_error_naming_the_scene(self):
        """VK-16: `sources` that are not two texts are a VidkitError that names the scene."""
        entry = parse_layer_spec({**SPLIT, "sources": ["only one"]})
        with self.assertRaises(VidkitError) as cm:
            entry_source(entry, scope())
        self.assertIn("SC-4", str(cm.exception))

    def test_vk_16_the_lint_accepts_one_line_per_picture_for_a_pair(self):
        """VK-16: a split whose source reads "A | B" passes the source line rule with a line "A" and a line "B", and fails when "B" is missing."""
        pair = SplitCompare(make_picture(), make_picture(), (0, 0, 10, 10), (0, 0, 10, 10), PaddedLanczosSampler(), "A | B", (0.0, 4.0), layout="columns")
        both = LayeredScene("SC-4", Composition(90, 160, 30, 4.0), (pair, SourceLineLayer("A", (0.0, 4.0)), SourceLineLayer("B", (0.0, 4.0))))
        one = LayeredScene("SC-4", Composition(90, 160, 30, 4.0), (pair, SourceLineLayer("A", (0.0, 4.0))))
        self.assertEqual(SourceLineRule().check(both), [])
        self.assertEqual(len(SourceLineRule().check(one)), 1)


if __name__ == "__main__":
    unittest.main()
