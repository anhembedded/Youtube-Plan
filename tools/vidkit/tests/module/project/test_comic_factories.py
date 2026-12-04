"""EPIC-040E AC4: the comic layer words of `scenes.json` reach the layers of `vidkit.comic` (VK-98, VK-156, VK-158, VK-159)."""
import unittest

from PIL import Image

from tests.module.project.test_layer_keys import Seconds
from vidkit.comic import (ColorShiftLayer, ComicSfxTextLayer, DeadpanHoldLayer, DiagonalSplitLayer, ExtractedBubbleOverlayLayer, ImpactFrameLayer, InsetPanelLayer,
                          ManpuOverlayLayer, MasterFrameMotionLayer, PanelBreakingLayer, PolygonPanelLayout, SpeedLinesLayer, VectorSpeechBubbleLayer)
from vidkit.core import PaddedLanczosSampler, Picture, PillowFrameBlender, Span, VidkitError
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.models.scene_keys import fx_keys
from vidkit.project.models.video_build import SceneScope

PIC = Picture(Image.new("RGBA", (64, 36), (40, 60, 90, 255)), (0, 0, 0))
SQUARE = [[0.1, 0.1], [0.9, 0.1], [0.9, 0.9], [0.1, 0.9]]


def scope():
    return SceneScope("SC-1", "", 4.0, (320, 180), {"VA-01": PIC, "VA-02": PIC, "VA-03": PIC}, {}, PaddedLanczosSampler(), PillowFrameBlender(), None, Seconds())


def make(entry):
    return standard_layer_registry().get(entry["fx"])().make(entry, scope())


class TestComicFactories(unittest.TestCase):
    def test_vk156_every_panel_kind_builds_its_layer(self):
        expected = {"polygon": PolygonPanelLayout, "inset": InsetPanelLayer, "panel_breaking": PanelBreakingLayer}
        for kind, cls in expected.items():
            with self.subTest(kind):
                layer = make({"fx": "comic-panel", "kind": kind, "picture": "VA-01", "cutout": "VA-02", "polygon": SQUARE, "span": [0, 2]})
                self.assertIsInstance(layer, cls)
                self.assertEqual(layer.span, Span(0.0, 2.0))
        split = make({"fx": "comic-panel", "kind": "diagonal_split", "pictures": ["VA-01", "VA-02"], "split_top_x": 0.6, "span": [0, 2]})
        self.assertIsInstance(split, DiagonalSplitLayer)

    def test_vk156_motion_and_the_four_signature_effects_build(self):
        self.assertIsInstance(make({"fx": "comic-motion", "picture": "VA-01", "motion_kind": "bob", "period_seconds": 1.5}), MasterFrameMotionLayer)
        for kind, cls in (("speed_lines", SpeedLinesLayer), ("impact_frame", ImpactFrameLayer), ("color_shift", ColorShiftLayer), ("deadpan_hold", DeadpanHoldLayer)):
            with self.subTest(kind):
                self.assertIsInstance(make({"fx": "comic-fx", "kind": kind, "span": [0, 1]}), cls)
        self.assertEqual(make({"fx": "comic-fx", "kind": "deadpan_hold", "min_silence_seconds": 2.0, "span": [0, 3]}).comic_tag().min_silence_seconds, 2.0)

    def test_vk158_bubbles_sfx_and_manpu_build_with_their_text(self):
        bubble = make({"fx": "comic-bubble", "style": "normal", "text": "Hi!", "box_ratio": [0.1, 0.1, 0.5, 0.3], "target_span": [0.2, 0.8], "span": [0, 1]})
        self.assertIsInstance(bubble, VectorSpeechBubbleLayer)
        self.assertEqual(bubble.text, "Hi!")
        overlay = make({"fx": "comic-bubble", "style": "extracted_overlay", "picture": "VA-03", "box_ratio": [0.1, 0.1, 0.5, 0.3], "span": [0, 1]})
        self.assertIsInstance(overlay, ExtractedBubbleOverlayLayer)
        self.assertEqual(make({"fx": "comic-sfx", "text": "POP!", "anchor_ratio": [0.5, 0.5], "span": [0, 1]}).text, "POP!")
        self.assertIsInstance(make({"fx": "comic-sfx", "text": "POP!", "anchor_ratio": [0.5, 0.5]}), ComicSfxTextLayer)
        self.assertIsInstance(make({"fx": "comic-manpu", "kind": "sweat", "head_center_ratio": [0.3, 0.4], "span": [0, 1]}), ManpuOverlayLayer)

    def test_vk42_a_bad_entry_names_the_scene_and_the_fix(self):
        bad = [{"fx": "comic-panel", "kind": "polygon", "picture": "VA-01", "polygon": [[0, 0]]}, {"fx": "comic-panel", "kind": "star", "picture": "VA-01", "polygon": SQUARE},
               {"fx": "comic-panel", "kind": "inset", "polygon": SQUARE}, {"fx": "comic-panel", "kind": "diagonal_split", "pictures": ["VA-01"]},
               {"fx": "comic-bubble", "text": "x"}, {"fx": "comic-bubble", "style": "normal", "box_ratio": [0.5, 0.5, 0.1, 0.1]},
               {"fx": "comic-sfx", "text": "x"}, {"fx": "comic-sfx", "anchor_ratio": [0.5, 0.5]}, {"fx": "comic-fx", "kind": "sparkle"},
               {"fx": "comic-motion", "picture": "VA-99"}, {"fx": "comic-manpu", "head_center_ratio": [0.1]}]
        for entry in bad:
            with self.subTest(entry), self.assertRaises(VidkitError) as caught:
                make(entry)
            self.assertEqual(caught.exception.scene, "SC-1")
            self.assertTrue(caught.exception.fix, "an error without a fix")

    def test_vk98_every_comic_word_has_typed_keys_and_reaches_the_registry(self):
        registry = set(standard_layer_registry().names())
        for word in ("comic-panel", "comic-motion", "comic-bubble", "comic-sfx", "comic-manpu", "comic-fx"):
            with self.subTest(word):
                self.assertIn(word, registry)
                self.assertTrue(fx_keys(word))


if __name__ == "__main__":
    unittest.main()
