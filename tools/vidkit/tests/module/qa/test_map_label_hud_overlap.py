"""Module tests for TextOverlapRule catching MapPlate label_rects vs FX-19/FX-20 HUD bounds (VK-88)."""
from __future__ import annotations

import unittest

from vidkit.core import Composition, Ctx, PillowCanvasFactory, PillowTextRenderer, Theme
from vidkit.fx import Dateline, MapPlate, SourceTag
from vidkit.qa import TextOverlapRule
from vidkit.scene import LayeredScene, SequentialScene, Slot


class _FontSource:
    def load(self, size: int):
        from PIL import ImageFont
        return ImageFont.load_default()

    def load_role(self, role: str, size: int):
        return self.load(size)

    def font(self, size: int, role: str = "title"):
        return self.load(size)


class TestMapLabelHudOverlap(unittest.TestCase):
    """Tests for VK-88."""

    def test_vk88_text_overlap_catches_map_label_and_fx19_fx20_hud(self) -> None:
        ctx = Ctx(Theme(), _FontSource(), None, PillowTextRenderer(), PillowCanvasFactory())
        plate = MapPlate(
            (0.0, 4.0), (100.0, 110.0, 10.0, 20.0),
            places=({"name": "Hà Nội", "lon": 102.0, "lat": 18.8, "side": "r", "tier": "major"},),
            fill=True,
        )
        rects = plate.label_rects((1920, 1080), ctx)
        self.assertTrue(len(rects) >= 1)
        x0, y0, x1, y1 = rects[0]
        y_frac = ((y0 + y1) / 2.0) / 1080.0
        x_frac = ((x0 + x1) / 2.0) / 1920.0
        hud_tag = SourceTag("record", "HỒ SƠ", (0.0, 4.0), x=x_frac, y=y_frac)
        hud_date = Dateline("1963", (0.0, 4.0), x=x_frac, y=y_frac)
        scene = LayeredScene("SC-1", Composition(1920, 1080, 30, 4.0), (plate, hud_tag, hud_date))
        findings = TextOverlapRule(ctx).check(scene)
        self.assertTrue(any(f.code == "LINT-OVERLAP" and "Hà Nội" in f.message for f in findings))


if __name__ == "__main__":
    unittest.main()
