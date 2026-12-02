"""Unit tests for the mesh warp (VK-136, D-199 section 3.9; no hole in the picture, VK-05)."""
import unittest

from PIL import Image, ImageChops

from vidkit.core import VidkitError
from vidkit.fx import BendField, MeshWarp, PinField, WarpPin, WaveField

GRAD = Image.linear_gradient("L").rotate(90).resize((64, 64)).convert("RGB")   # brightness grows left to right
FLAT = Image.new("RGB", (64, 64), (200, 200, 200))


class TestVk136MeshWarp(unittest.TestCase):
    def test_vk136_zero_amount_or_zero_field_changes_nothing(self):
        """VK-136: amount 0 returns the picture; a wave of amplitude 0 leaves it equal."""
        self.assertIs(MeshWarp(8).apply(GRAD, BendField(0.2), 0.0, 0.0), GRAD)
        out = MeshWarp(8).apply(GRAD, WaveField(0.0, 0.3, 1.0), 0.0)
        self.assertLess(max(ImageChops.difference(out, GRAD).getextrema())[1], 3)

    def test_vk136_a_pin_that_stays_keeps_its_point_and_a_moving_pin_moves_content(self):
        """VK-136: a pin with at == to leaves the picture alone; a pin pulling right moves the bright side towards the right."""
        two = PinField([WarpPin((0.2, 0.5), (0.2, 0.5)), WarpPin((0.8, 0.5), (0.9, 0.5))])
        out = MeshWarp(16).apply(GRAD, two, 0.0)
        self.assertLess(abs(out.getpixel((13, 32))[0] - GRAD.getpixel((13, 32))[0]), 6)     # next to the fixed pin: stays
        self.assertGreater(abs(out.getpixel((51, 32))[0] - GRAD.getpixel((51, 32))[0]), 6)  # next to the moving pin: moves
        moved = MeshWarp(16).apply(GRAD, PinField([WarpPin((0.5, 0.5), (0.7, 0.5))]), 0.0)
        self.assertLess(moved.getpixel((36, 32))[0], GRAD.getpixel((36, 32))[0])   # content moved right, so this point now shows darker (left) content

    def test_vk136_no_hole_opens_even_with_a_large_shift(self):
        """VK-136: a uniform picture stays uniform everywhere after a strong bend (no black gap at the edges)."""
        out = MeshWarp(16).apply(FLAT, BendField(0.4), 0.0)
        self.assertEqual(out.getextrema(), ((200, 200), (200, 200), (200, 200)))

    def test_vk136_wave_changes_with_time_and_is_deterministic(self):
        """VK-136: the same time gives the same picture; another time gives a different one."""
        w = WaveField(0.05, 0.25, 1.0)
        a, b = MeshWarp(16).apply(GRAD, w, 0.1), MeshWarp(16).apply(GRAD, w, 0.1)
        self.assertIsNone(ImageChops.difference(a, b).getbbox())
        self.assertIsNotNone(ImageChops.difference(a, MeshWarp(16).apply(GRAD, w, 0.3)).getbbox())

    def test_vk136_bad_grid_and_pin_outside_the_frame_name_the_fix(self):
        """VK-136: a grid outside 2..64 and a pin outside the frame are refused with a fix."""
        with self.assertRaises(VidkitError) as cm:
            MeshWarp(200)
        self.assertIn("between 2 and 64", cm.exception.fix)
        with self.assertRaises(VidkitError) as cm2:
            WarpPin((1.5, 0.5), (0.5, 0.5))
        self.assertIn("between 0 and 1", cm2.exception.fix)


if __name__ == "__main__":
    unittest.main()
