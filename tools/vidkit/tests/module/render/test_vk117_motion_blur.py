"""Tests for `DefaultMotionBlurPolicy` (VK-117)."""
import unittest
from PIL import Image

from vidkit.render import DefaultMotionBlurPolicy


class TestVk117MotionBlur(unittest.TestCase):
    def test_vk117_motion_blur_threshold_and_blend(self):
        """VK-117: motion blur turns on only for `final` above threshold and blends 3 frames."""
        p = DefaultMotionBlurPolicy(120.0)
        self.assertTrue(p.should_blur(180.0, "final"))
        self.assertFalse(p.should_blur(180.0, "preview"))
        self.assertFalse(p.should_blur(60.0, "final"))
        f1 = Image.new("RGBA", (8, 8), (0, 0, 0, 255))
        f2 = Image.new("RGBA", (8, 8), (150, 150, 150, 255))
        f3 = Image.new("RGBA", (8, 8), (255, 255, 255, 255))
        out = p.blend_frames((f1, f2, f3))
        self.assertTrue(100 <= out.getpixel((4, 4))[0] <= 170)
