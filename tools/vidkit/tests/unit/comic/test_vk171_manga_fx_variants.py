"""Unit tests for the 4 manga FX variants in `comic-fx` (VK-171, PRO-014)."""
from __future__ import annotations

from types import SimpleNamespace
import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx
from vidkit.comic import (
    DirectionalSpeedLinesLayer,
    ImpactBurstLayer,
    RadialFocusLinesLayer,
    VerticalGloomLinesLayer,
)
from vidkit.core import Picture, PillowCanvas, Span
from vidkit.project.impl.comic_factories import ComicFxFactory, ComicPanelFactory


class Vk171MangaFxVariantsTests(unittest.TestCase):
    """VK-171: 4 manga FX variants, fade envelopes, and SplitAttentionRule defaults."""
    def setUp(self) -> None:
        self.ctx = make_ctx()
        self.span = Span(0.0, 1.0)

    def test_four_variants_render_and_respect_fade(self) -> None:
        layers = [
            RadialFocusLinesLayer(self.span, opacity=0.30, fade_in_seconds=0.2, fade_out_seconds=0.2),
            VerticalGloomLinesLayer(self.span, opacity=0.30, fade_in_seconds=0.2, fade_out_seconds=0.2),
            DirectionalSpeedLinesLayer(self.span, opacity=0.70, fade_in_seconds=0.2, fade_out_seconds=0.2),
            ImpactBurstLayer(self.span, opacity=0.85, fade_in_seconds=0.2, fade_out_seconds=0.2),
        ]
        blank_bytes = PillowCanvas((128, 128), (0, 0, 0)).image.tobytes()
        for layer in layers:
            c_mid = PillowCanvas((128, 128), (0, 0, 0))
            layer.draw(c_mid, 0.5, self.ctx)
            self.assertNotEqual(c_mid.image.tobytes(), blank_bytes)

            c_start = PillowCanvas((128, 128), (0, 0, 0))
            layer.draw(c_start, 0.0, self.ctx)
            self.assertEqual(c_start.image.tobytes(), blank_bytes)

    def test_split_attention_disruptive_defaults(self) -> None:
        self.assertFalse(RadialFocusLinesLayer(self.span, opacity=0.25).comic_tag().disruptive)
        self.assertTrue(RadialFocusLinesLayer(self.span, opacity=0.75).comic_tag().disruptive)
        self.assertFalse(VerticalGloomLinesLayer(self.span, opacity=0.30).comic_tag().disruptive)
        self.assertTrue(DirectionalSpeedLinesLayer(self.span).comic_tag().disruptive)
        self.assertTrue(ImpactBurstLayer(self.span).comic_tag().disruptive)

    def test_factories_parse_split_keys_and_fx_kinds(self) -> None:
        pic = Picture(Image.new("RGBA", (32, 32), (10, 20, 30, 255)), (10, 20, 30))
        scope = SimpleNamespace(name="S1", source="MasterFrame", seconds=1.0, pictures={"a": pic, "b": pic})
        panel = ComicPanelFactory().make(
            {
                "fx": "comic-panel",
                "kind": "diagonal_split",
                "pictures": ["a", "b"],
                "split_keys": [
                    {"at": 0.0, "split_top_x": 1.0, "split_bottom_x": 1.0},
                    {"at": 0.5, "split_top_x": 0.45, "split_bottom_x": 0.35, "easing": "ease_out"},
                ],
            },
            scope,
        )
        self.assertEqual(round(panel.panel_polygon(0.5, (100, 100))[0][0], 1), 45.0)

        fx_factory = ComicFxFactory()
        for kind in ("radial_focus_lines", "gloom_lines", "directional_lines", "impact_burst"):
            layer = fx_factory.make({"fx": "comic-fx", "kind": kind, "opacity": 0.3}, scope)
            self.assertEqual(layer.comic_tag().role, "comic_fx")


if __name__ == "__main__":
    unittest.main()
