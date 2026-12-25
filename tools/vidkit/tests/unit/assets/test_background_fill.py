"""EPIC-054E: manual background fills preserve the unmasked area."""
import unittest

from PIL import Image, ImageDraw

from vidkit.assets import fill_background
from vidkit.core import VidkitError


class TestBackgroundFill(unittest.TestCase):
    def test_three_methods_fill_rectangular_subject(self):
        image = Image.new("RGB", (80, 60), (30, 70, 90))
        mask = Image.new("L", image.size)
        ImageDraw.Draw(image).rectangle((10, 20, 20, 30), fill=(240, 20, 20))
        ImageDraw.Draw(mask).rectangle((10, 20, 20, 30), fill=255)
        for method in ("blur-fill", "clone-mirror", "opencv-inpaint"):
            with self.subTest(method=method):
                result = fill_background(image, mask, method)
                self.assertEqual(result.getpixel((70, 50)), image.getpixel((70, 50)))
                self.assertNotEqual(result.getpixel((15, 25)), image.getpixel((15, 25)))

    def test_mirror_sampling_a_masked_area_is_rejected(self):
        image = Image.new("RGB", (20, 20))
        mask = Image.new("L", image.size)
        ImageDraw.Draw(mask).rectangle((8, 3, 11, 12), fill=255)
        with self.assertRaises(VidkitError):
            fill_background(image, mask, "clone-mirror")
