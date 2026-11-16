"""Module tests: the two options that bring back the first look of the split compare (VK-58, VK-48; owner, 2026-11-16: the first scenes stay as they were)."""
import unittest

from PIL import ImageChops

from tests.regression.test_regression_split_compare import SIZE, SPAN, frame, split
from tests.fakes.doubles import FlatLayer
from vidkit.core import PaddedLanczosSampler
from vidkit.fx import SplitCompare
from tests.regression.test_regression_split_compare import BOXES, PIC


def make(**kw):
    return SplitCompare(PIC, PIC, BOXES[0], BOXES[1], PaddedLanczosSampler(), "A | B", SPAN, push=0.05, margin=1.45, **kw)


class TestSplitCompareOptions(unittest.TestCase):
    def test_label_gap_zero_lets_the_labels_follow_the_pictures_alone(self):
        """VK-58: with `label_gap` 0 the labels are set from the boxes only (the first look), so late in a long push they sit where the clamped ones do not; the default keeps them apart."""
        t = 12.8
        labels = ("UPPER LABEL", "LOWER LABEL")
        first_look, clamped = frame(make(labels=labels, label_gap=0), t), frame(make(labels=labels), t)
        self.assertIsNotNone(ImageChops.difference(first_look, clamped).getbbox())

    def test_reveal_under_false_paints_the_background_while_sliding(self):
        """VK-58: with `reveal_under` false the effect paints the theme background first (the first look), so the vacated side is not the layer below."""
        shot = frame(make(reveal_under=False), SPAN[0] + 0.1, under=FlatLayer((10, 200, 10)))
        self.assertNotEqual(shot.getpixel((SIZE[0] - 2, 10)), (10, 200, 10))


if __name__ == "__main__":
    unittest.main()
