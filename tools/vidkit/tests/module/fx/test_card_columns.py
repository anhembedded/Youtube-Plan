"""Module tests: a text card in one column of the frame, so two cards stand side by side (VK-69, AMN-13 long/en shots S25, S63, S72; 2026-11-21)."""
from __future__ import annotations

import unittest

from PIL import ImageChops, Image

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme, VidkitError
from vidkit.fx import InfoCard, LabelCardPainter, PanelCardPainter

SIZE = (1920, 1080)
THEME = Theme(reference_width=1920, reference_height=1080, safe_left=150, safe_right=1770)
LINES = ["Left side", "A line of the card"]


def card(painter, column=None, y=0.5):
    return InfoCard(LINES, (0.0, 4.0), y=y, painter=painter(), column=column)


class TestCardColumns(unittest.TestCase):
    def test_vk_69_a_card_stays_inside_its_column(self):
        """VK-69: with `column` "left" or "right" the panel lies inside that half of the frame; with the default it is centred."""
        ctx = make_ctx(THEME)
        for painter in (PanelCardPainter, LabelCardPainter):
            with self.subTest(painter=painter.__name__):
                left, right = card(painter, "left").bounds(3.0, ctx, SIZE), card(painter, "right").bounds(3.0, ctx, SIZE)
                self.assertLessEqual(left.x1, SIZE[0] / 2)
                self.assertGreaterEqual(right.x0, SIZE[0] / 2)
                centred = card(painter).bounds(3.0, ctx, SIZE)
                self.assertAlmostEqual((centred.x0 + centred.x1) / 2, SIZE[0] / 2, delta=2)

    def test_vk_69_the_text_size_is_not_shrunk_by_the_column(self):
        """VK-69: a card in a column keeps the text height of a full-width card (readable on a phone); only its width is limited."""
        ctx = make_ctx(THEME)
        for painter in (PanelCardPainter, LabelCardPainter):
            with self.subTest(painter=painter.__name__):
                full, part = card(painter).bounds(3.0, ctx, SIZE), card(painter, "left").bounds(3.0, ctx, SIZE)
                self.assertAlmostEqual(full.y1 - full.y0, part.y1 - part.y0, delta=3)

    def test_vk_69_two_cards_side_by_side_do_not_overlap_and_both_draw(self):
        """VK-69: a left and a right card on one frame leave ink in both halves and nothing across the middle gap."""
        ctx = make_ctx(THEME)
        for painter in (PanelCardPainter, LabelCardPainter):
            with self.subTest(painter=painter.__name__):
                canvas = PillowCanvas(SIZE, (18, 22, 26))
                for column in ("left", "right"):
                    card(painter, column).draw(canvas, 3.0, ctx)
                diff = ImageChops.difference(canvas.image.convert("RGB"), Image.new("RGB", SIZE, (18, 22, 26))).convert("L").point(lambda v: 255 if v > 10 else 0)
                mid = SIZE[0] // 2
                self.assertIsNotNone(diff.crop((0, 0, mid, SIZE[1])).getbbox())
                self.assertIsNotNone(diff.crop((mid, 0, SIZE[0], SIZE[1])).getbbox())
                self.assertIsNone(diff.crop((mid - 6, 0, mid + 6, SIZE[1])).getbbox(), "ink in the middle gap")

    def test_vk_69_a_column_may_be_two_fractions_of_the_width(self):
        """VK-69: `column` may be a pair (left, right) of fractions of the frame width."""
        box = card(PanelCardPainter, (0.5, 1.0)).bounds(3.0, make_ctx(THEME), SIZE)
        self.assertGreaterEqual(box.x0, SIZE[0] / 2)

    def test_vk_69_a_bad_column_is_a_vidkit_error_with_a_fix(self):
        """VK-69: an unknown column word or a pair outside 0..1 is a VidkitError with a fix."""
        for bad in ("middle", (0.6, 0.4), (-0.1, 0.5)):
            with self.subTest(bad=bad), self.assertRaises(VidkitError) as cm:
                card(PanelCardPainter, bad)
            self.assertIn("fix:", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
