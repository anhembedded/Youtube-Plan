import unittest

from tests.fakes.doubles import make_picture
from vidkit.core import VidkitError
from vidkit.fx import GridCell
from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep
from vidkit.project.impl.layer_factories import CardFactory, GridFactory, PanFactory, SpotlightFactory, SplitFactory
from vidkit.fx import InfoCard, TwoLayerCard
from vidkit.project.models.video_build import SceneScope


class Seconds:
    def at(self, scene, moment):
        return float(moment) if not isinstance(moment, str) else 4.0


def scope():
    cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep())
    camera = cameras.build([CameraKey(0.0, CameraBox(32, 32, 40))], (64, 64), (90, 160))
    pictures = {"A": make_picture(), "B": make_picture()}
    return SceneScope("SC-1", "", 4.0, (90, 160), pictures, {"main": camera}, PaddedLanczosSampler(), PillowFrameBlender(), cameras, Seconds())


SPLIT = {"fx": "FX-06", "pictures": ["A", "B"], "boxes": [[10, 10, 50, 50], [20, 20, 60, 60]]}


class TestLayerTuningKeys(unittest.TestCase):
    def test_a_split_takes_slide_push_and_margin_and_keeps_its_defaults_without_them(self):
        """VK-58 (video 06, SC-2: the halves slid in again at every change of detail and could not be made quicker): `slide`, `push` and `margin` of an FX-06 entry reach the
        effect as numbers; an entry without them keeps the effect's own values."""
        plain = SplitFactory().make(SPLIT, scope())
        tuned = SplitFactory().make({**SPLIT, "slide": 0.1, "push": 0.1, "margin": 2.5}, scope())
        self.assertEqual((plain._slide, plain._push, plain._margin), (0.6, 0.05, 1.7))
        self.assertEqual((tuned._slide, tuned._push, tuned._margin), (0.1, 0.1, 2.5))

    def test_split_entries_with_spans_change_the_detail_one_after_another(self):
        """VK-58: two FX-06 entries with spans one after the other are on at different times only, so one scene can show a new detail at each cue of the voice."""
        first = SplitFactory().make({**SPLIT, "span": [0, 2]}, scope())
        second = SplitFactory().make({**SPLIT, "span": [2, "end"], "boxes": [[0, 0, 30, 30], [5, 5, 40, 40]]}, scope())
        self.assertEqual((first.amount(1.0), second.amount(1.0)), (1.0, 0.0))
        self.assertEqual((first.amount(3.0), second.amount(3.0)), (0.0, 1.0))

    def test_a_spotlight_takes_dim_and_a_picture_layer_takes_a_span(self):
        """VK-58: `dim` of an FX-03 entry sets how dark the rest of the frame gets (0.6 without it); an FX-02 entry with a `span` shows its picture only then."""
        s = scope()
        self.assertEqual(SpotlightFactory().make({"fx": "FX-03", "camera": "main", "box": [10, 10, 50, 50]}, s)._dim, 0.6)
        self.assertEqual(SpotlightFactory().make({"fx": "FX-03", "camera": "main", "box": [10, 10, 50, 50], "dim": 0.35}, s)._dim, 0.35)
        layer = PanFactory().make({"fx": "FX-02", "picture": "A", "camera": "main", "span": [1, 3]}, s)
        from vidkit.core import Span
        self.assertEqual(layer.span, Span(1.0, 3.0))

    def test_a_card_takes_y_and_size_as_numbers(self):
        """VK-58 (VK-56 cards): `y` (fraction of the height) and `size` (pixels) of a card entry reach the card; the text may be written for two languages at once."""
        lines = ["ONE", "---", {"text": "TWO", "style": "body"}]
        card = CardFactory(InfoCard).make({"fx": "FX-07", "lines": lines, "span": [0, 2], "y": 0.15, "size": 40}, scope())
        self.assertEqual((card._y, card.size), (0.15, 40))
        two = CardFactory(TwoLayerCard).make({"fx": "FX-10", "lines": lines, "y": 0.42, "size": 34}, scope())
        self.assertEqual((two._y, two.size), (0.42, 34))

    def test_the_other_keys_of_a_grid_and_a_wrong_number_of_pictures(self):
        """VK-60 (independent review, 2026-11-13: dropping `since` in the factory was not caught): `since`, `slide`, `push` and `margin` of an FX-16 entry reach the effect, and
        without them it keeps its own values; a split or a grid with one or three pictures is a VidkitError that names the scene, not a bare ValueError."""
        entry = {"fx": "FX-16", "pictures": ["A", "B"], "focus": [10, 10, 50, 50], "cells": [{"box": [0, 0, 20, 20], "label": "A", "at": 1.0}]}
        plain, tuned = GridFactory().make(entry, scope()), GridFactory().make({**entry, "since": 2, "slide": 0.8, "push": 0.1, "margin": 2.0}, scope())
        self.assertEqual((plain._since, plain._slide, plain._push, plain._margin), (0.0, 0.4, 0.05, 1.7))
        self.assertEqual((tuned._since, tuned._slide, tuned._push, tuned._margin), (2.0, 0.8, 0.1, 2.0))
        for factory, spec in ((GridFactory(), entry), (SplitFactory(), SPLIT)):
            for pictures in (["A"], ["A", "B", "A"]):
                with self.subTest(type(factory).__name__, pictures=pictures), self.assertRaises(VidkitError) as cm:
                    factory.make({**spec, "pictures": pictures}, scope())
                self.assertEqual(cm.exception.scene, "SC-1")
                self.assertIn("two", str(cm.exception))

    def test_a_grid_entry_makes_a_detail_grid_with_its_cells_at_the_voice_cues(self):
        """VK-60: an FX-16 entry gives the effect its two pictures, the focus of the top one and every cell with its box, label and second (a cue of the voice is resolved to
        scene seconds; a margin is kept when the cell has one); a cell without a label is an error that names the effect."""
        entry = {"fx": "FX-16", "pictures": ["A", "B"], "focus": [10, 10, 50, 50], "columns": 2, "split": 0.4,
                 "cells": [{"box": [0, 0, 20, 20], "label": "ROBE", "at": 1.5}, {"box": [5, 5, 30, 30], "label": "ALL", "at": "end", "margin": 1.05}]}
        layer = GridFactory().make(entry, scope())
        self.assertEqual(layer._cells, (GridCell((0.0, 0.0, 20.0, 20.0), "ROBE", 1.5), GridCell((5.0, 5.0, 30.0, 30.0), "ALL", 4.0, 1.05)))
        self.assertEqual((layer._columns, layer._split, layer.fx_id), (2, 0.4, "FX-16"))
        bad = {**entry, "cells": [{"box": [0, 0, 20, 20], "at": 1.0}]}
        with self.assertRaises(VidkitError) as cm:
            GridFactory().make(bad, scope())
        self.assertIn("label", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
