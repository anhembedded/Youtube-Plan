"""Unit tests: FX-22 placed near its object, inside the safe area, at a readable size (VK-74; AMN-13 long/en shots S02, S21, S59; 2026-11-21)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import Theme, VidkitError
from vidkit.fx import ObjectCaption

SIZE = (1920, 1080)
THEME = Theme(reference_width=1920, reference_height=1080, safe_left=150, safe_right=1770)
CTX = make_ctx(THEME)


def bounds(**kw):
    return ObjectCaption("Maddox", (0.0, 4.0), lines=["USS Maddox (DD-731)", "Gulf of Tonkin"], **kw).bounds(2.0, CTX, SIZE)


class TestObjectCaptionPlacement(unittest.TestCase):
    def test_vk_74_a_placed_caption_starts_at_its_anchor(self):
        """VK-74: with `at` the left aligned block starts at that point of the frame (a fraction of the width and height)."""
        box = bounds(at=(0.40, 0.55))
        self.assertAlmostEqual(box.x0, 0.40 * SIZE[0], delta=24)
        self.assertAlmostEqual(box.y0, 0.55 * SIZE[1], delta=24)

    def test_vk_74_align_right_and_center_set_which_edge_sits_at_the_anchor(self):
        """VK-74: `align` "right" ends the block at the anchor, "center" centres it on the anchor."""
        right, centre = bounds(at=(0.60, 0.5), align="right"), bounds(at=(0.50, 0.5), align="center")
        self.assertAlmostEqual(right.x1, 0.60 * SIZE[0], delta=24)
        self.assertAlmostEqual((centre.x0 + centre.x1) / 2, 0.50 * SIZE[0], delta=24)

    def test_vk_74_the_block_is_pushed_inside_the_safe_area(self):
        """VK-74: an anchor near an edge never puts ink outside the safe area (150 to 1770 on the reference frame) or off the frame vertically."""
        for at, align in (((0.0, 0.5), "left"), ((1.0, 0.5), "left"), ((1.0, 0.5), "right"), ((0.0, 0.5), "right"), ((0.5, 1.0), "center"), ((0.5, 0.0), "center")):
            with self.subTest(at=at, align=align):
                box = bounds(at=at, align=align)
                self.assertGreaterEqual(box.x0, 150 - 2)
                self.assertLessEqual(box.x1, 1770 + 2)
                self.assertGreaterEqual(box.y0, 0)
                self.assertLessEqual(box.y1, SIZE[1] - 0.04 * SIZE[1] + 2)

    def test_vk_74_a_placed_caption_is_larger_than_the_old_corner_caption(self):
        """VK-74 (F-2): at 1920 x 1080 the placed caption reads at a phone size: its text is taller than the old corner caption's, whose size followed the frame height over the reference width."""
        old, placed = bounds(), bounds(at=(0.4, 0.5))
        self.assertGreater(placed.y1 - placed.y0, 1.5 * (old.y1 - old.y0))

    def test_vk_74_size_scales_the_text(self):
        """VK-74: `size` sets the name's pixel size on the reference frame; a larger size gives a taller block."""
        small, big = bounds(at=(0.4, 0.4), size=60), bounds(at=(0.4, 0.4), size=96)
        self.assertGreater(big.y1 - big.y0, small.y1 - small.y0)

    def test_vk_74_without_at_the_corner_caption_is_unchanged(self):
        """VK-74: no `at` keeps the first look: the top is 10.5 percent of the frame height."""
        self.assertAlmostEqual(bounds().y0, 0.105 * SIZE[1], delta=12)

    def test_vk_74_bad_placement_is_a_vidkit_error_with_a_fix(self):
        """VK-74: an anchor outside 0..1, an unknown `align` or a size below 20 is a VidkitError with a fix."""
        for kw in ({"at": (1.2, 0.5)}, {"at": (0.5,)}, {"at": (0.5, 0.5), "align": "up"}, {"at": (0.5, 0.5), "size": 10}):
            with self.subTest(kw=kw), self.assertRaises(VidkitError) as cm:
                ObjectCaption("X", (0.0, 1.0), **kw)
            self.assertIn("fix:", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
