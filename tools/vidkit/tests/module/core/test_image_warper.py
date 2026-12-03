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
