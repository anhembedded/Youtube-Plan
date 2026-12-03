import unittest

from PIL import Image

from vidkit.core import Affine, CvImageWarper, ImageWarper, PillowImageWarper
from tests.contracts import check_samples


def picture():
    """A smooth gradient with a soft-edged disc, like a photograph; a hard checker would only measure how each resampler rings on a step."""
    img = Image.new("RGBA", (96, 64))
    for x in range(96):
        for y in range(64):
            d = ((x - 48) ** 2 + (y - 32) ** 2) ** 0.5
            img.putpixel((x, y), (x * 2, y * 4, 120 + int(60 * max(0.0, 1 - d / 30)), 255))
    return img


class TestImageWarper(unittest.TestCase):
    SAMPLES = {PillowImageWarper: PillowImageWarper, CvImageWarper: CvImageWarper}

    def test_every_warper_gives_a_transparent_rgba_image_of_the_asked_size_and_leaves_outside_empty(self):
        """VK-155, VK-47: each warper returns RGBA of `size`; pixels the picture does not reach stay fully transparent; a singular map is a ValueError."""
        for cls, warper in check_samples(self, ImageWarper, self.SAMPLES):
            out = warper.warp(Affine.translate(20.5, 10.25), picture(), (160, 100))
            self.assertEqual((out.mode, out.size), ("RGBA", (160, 100)), cls.__name__)
            self.assertEqual(out.getpixel((2, 2))[3], 0, cls.__name__)
            self.assertGreater(out.getpixel((60, 40))[3], 0, cls.__name__)
            with self.assertRaises(ValueError):
                warper.warp(Affine(0, 0, 0, 0, 0, 0), picture(), (8, 8))

    def test_opencv_and_pillow_agree_within_a_small_mean_difference_on_pan_zoom_and_shrink(self):
        """VK-155: over the opaque interior the OpenCV warp differs from Pillow's by under 1.0 of 255 on average for a pan and zoom, under 0.1 for an exact half-size
        shrink, under 2.0 for a third-size shrink with a shift (the bounds only ever tighten; the alpha edge, where one pixel can differ by 255, is not in the interior)."""
        import numpy as np
        cases = {"pan_zoom": (Affine.scale(1.7).then(Affine.translate(-12.3, -7.9)), 1.0), "half": (Affine.scale(0.5), 0.1),
                 "third": (Affine.scale(0.33).then(Affine.translate(4.4, 2.2)), 2.0)}
        for name, (m, bound) in cases.items():
            a = np.asarray(PillowImageWarper().warp(m, picture(), (160, 100))).astype(int)
            b = np.asarray(CvImageWarper().warp(m, picture(), (160, 100))).astype(int)
            inside = (a[..., 3] == 255) & (b[..., 3] == 255)
            self.assertGreater(int(inside.sum()), 100, name)
            self.assertLess(float(np.abs(a - b)[inside][:, :3].mean()), bound, name)

    def test_regression_vk155_translucent_edge_keeps_white_rgb_when_shrunk(self):
        """VK-155, N4: premultiplication before area reduction prevents gray fringes on transparent backgrounds (EPIC-039I, 2026-12-03)."""
        from vidkit.core.impl import cv_image_warper
        if cv_image_warper.cv2 is None:
            self.skipTest("OpenCV optional dependency is not installed")
        image = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
        for x in range(21, 80):
            for y in range(21, 80):
                image.putpixel((x, y), (255, 255, 255, 255))
        out = CvImageWarper().warp(Affine.scale(0.5), image, (50, 50))
        self.assertEqual(out.getpixel((10, 25)), (255, 255, 255, 128))

    def test_regression_vk155_non_divisible_shrink_keeps_the_last_source_pixels(self):
        """VK-155, N5: a 97x65 image reduced by three keeps non-divisible right and bottom remainder pixels visible (EPIC-039I, 2026-12-03)."""
        from vidkit.core.impl import cv_image_warper
        if cv_image_warper.cv2 is None:
            self.skipTest("OpenCV optional dependency is not installed")
        image = Image.new("RGBA", (97, 65), (255, 255, 255, 255))
        out = CvImageWarper().warp(Affine.scale(0.33), image, (40, 30))
        self.assertGreater(out.getpixel((31, 21))[3], 0)

    def test_regression_vk155_extreme_shrink_padding_is_bounded_by_the_source(self):
        """VK-155, N5: an extreme shrink of a small source does not allocate a factor-sized padding image (EPIC-039I, 2026-12-03)."""
        from vidkit.core.impl import cv_image_warper
        from unittest.mock import patch
        if cv_image_warper.cv2 is None:
            self.skipTest("OpenCV optional dependency is not installed")
        with patch.object(cv_image_warper.np, "pad", side_effect=AssertionError("small source must not be padded into a huge square")):
            out = CvImageWarper().warp(Affine.scale(0.0001), Image.new("RGBA", (1, 16_384), (20, 40, 60, 255)), (1, 1))
        self.assertEqual(out.size, (1, 1))
