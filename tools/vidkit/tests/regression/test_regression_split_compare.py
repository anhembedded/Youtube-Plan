"""Regression tests for two defects of the split compare (FX-06) found in the review of the Short VP-006 (owner's review of the build, 2026-11-16; VK-48, VK-29)."""
from __future__ import annotations

import unittest

from PIL import Image, ImageChops

from tests.fakes.doubles import FlatLayer, make_ctx, make_picture
from vidkit.core import PaddedLanczosSampler, PillowCanvas
from vidkit.fx import SplitCompare

SIZE, SPAN = (540, 960), (1.0, 13.0)
PIC = make_picture(2000, 1300, rect=(500, 100, 950, 575), colour=(60, 90, 60))
BOXES = ((500, 100, 950, 575), (300, 100, 750, 575))


def split(labels=None, push=0.05, margin=1.45) -> SplitCompare:
    return SplitCompare(PIC, PIC, BOXES[0], BOXES[1], PaddedLanczosSampler(), "A | B", SPAN, push=push, margin=margin, labels=labels)


def frame(layer, t: float, under=None) -> Image.Image:
    canvas = PillowCanvas(SIZE, (18, 22, 26))
    ctx = make_ctx()
    if under is not None:
        under.draw(canvas, t, ctx)
    layer.draw(canvas, t, ctx)
    return canvas.image.convert("RGB")


class TestSplitCompareRegression(unittest.TestCase):
    def test_regression_split_compare_labels_stay_on_their_side_of_the_divider_while_the_halves_push_in(self):
        """Video VP-006 SC-7 (owner's review, 2026-11-16): the two labels were set from the picture boxes, so while both halves pushed in the objects grew toward the divider and the labels
        met and ran into one blot of letters. Late in a long span the ink of each label and its measuring line must stay clear of the divider on its own side."""
        half = SIZE[1] // 2
        for t in (1.7, 7.0, 12.8):
            with self.subTest(t=t):
                diff = ImageChops.difference(frame(split(("UPPER LABEL", "LOWER LABEL")), t), frame(split(), t)).convert("L").point(lambda v: 255 if v > 40 else 0)
                upper, lower = diff.crop((0, 0, SIZE[0], half)).getbbox(), diff.crop((0, half, SIZE[0], SIZE[1])).getbbox()
                self.assertIsNotNone(upper)
                self.assertIsNotNone(lower)
                self.assertLessEqual(upper[3], half - 20, f"the upper label reaches the divider at {t} s")
                self.assertGreaterEqual(lower[1] + half, half + 20, f"the lower label reaches the divider at {t} s")

    def test_regression_split_compare_shows_the_layer_below_while_the_halves_slide_in(self):
        """Video VP-006 SC-7 (owner's review, 2026-11-16): the effect painted the theme's grey over the whole frame before the halves slid in, so the frame was an empty grey for about a
        second while the voice was already speaking. While the halves slide the places they have not reached yet show what lies under the effect."""
        green = FlatLayer((10, 200, 10))
        t = SPAN[0] + 0.1
        shot = frame(split(), t, under=green)
        w, h = SIZE
        self.assertEqual(shot.getpixel((w - 2, 10)), (10, 200, 10), "the upper half's vacated side is grey")
        self.assertEqual(shot.getpixel((1, h - 10)), (10, 200, 10), "the lower half's vacated side is grey")
        settled = frame(split(), SPAN[0] + 3.0, under=green)
        self.assertNotEqual(settled.getpixel((w - 2, 10)), (10, 200, 10))


if __name__ == "__main__":
    unittest.main()
