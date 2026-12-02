"""Unit tests for the adjustment layer (VK-129, D-199 section 3.2)."""
import unittest

from vidkit.core import PillowCanvas, Span
from vidkit.scene import AdjustSpec, AdjustmentLayer

from tests.fakes.doubles import make_ctx


def _draw(spec: AdjustSpec, base=(200, 100, 50)) -> tuple:
    canvas = PillowCanvas((8, 8), base)
    AdjustmentLayer(Span(0.0, 1.0), spec).draw(canvas, 0.5, make_ctx())
    return canvas.image.getpixel((4, 4))[:3]


class TestVk129Adjustment(unittest.TestCase):
    def test_vk129_identity_changes_nothing(self):
        """VK-129: an identity adjustment leaves the pixels as they were."""
        self.assertEqual(_draw(AdjustSpec()), (200, 100, 50))

    def test_vk129_brightness_darkens_what_is_below(self):
        """VK-129: brightness 0.5 halves the colours below the layer."""
        self.assertEqual(_draw(AdjustSpec(brightness=0.5)), (100, 50, 25))

    def test_vk129_strength_mixes_the_result_with_the_original(self):
        """VK-129: strength 0.5 lands halfway between the original and the adjusted colour."""
        r, g, b = _draw(AdjustSpec(brightness=0.0, strength=0.5))
        self.assertEqual((r, g, b), (100, 50, 25))

    def test_vk129_saturation_zero_gives_grey(self):
        """VK-129: saturation 0 makes the three channels equal."""
        r, g, b = _draw(AdjustSpec(saturation=0.0))
        self.assertTrue(abs(r - g) <= 1 and abs(g - b) <= 1)

    def test_vk129_describe_lists_only_changed_parameters(self):
        """VK-129: `--info` text names only what differs from the identity."""
        self.assertEqual(AdjustSpec(brightness=0.8, blur=2.0).describe(), "adjust brightness=0.8 blur=2.0")
        self.assertEqual(AdjustSpec().describe(), "adjust identity")


if __name__ == "__main__":
    unittest.main()
