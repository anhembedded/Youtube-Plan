"""EPIC-054E: manual cutouts retain master-space geometry and soft alpha."""
import unittest

from PIL import Image

from vidkit.assets.impl.aligned_cutout import aligned_cutout
from vidkit.core import VidkitError


class TestAlignedCutout(unittest.TestCase):
    def test_soft_mask_preserves_pixels_and_coordinates(self):
        master = Image.new("RGB", (4, 3), (111, 42, 20))
        mask = Image.new("L", (4, 3))
        mask.putpixel((2, 1), 128)
        result = aligned_cutout(master, mask)
        self.assertEqual(result.size, master.size)
        self.assertEqual(result.getpixel((2, 1)), (111, 42, 20, 128))
        self.assertEqual(result.getpixel((0, 0)), (111, 42, 20, 0))

    def test_mismatched_size_and_colour_mask_are_rejected(self):
        image = Image.new("RGB", (4, 3))
        for mask in (Image.new("L", (3, 3)), Image.new("RGB", (4, 3))):
            with self.subTest(mode=mask.mode, size=mask.size):
                with self.assertRaises(VidkitError):
                    aligned_cutout(image, mask)

    def test_existing_alpha_is_multiplied_by_mask(self):
        image = Image.new("RGBA", (1, 1), (80, 40, 20, 128))
        result = aligned_cutout(image, Image.new("L", (1, 1), 128))
        self.assertEqual(result.getpixel((0, 0)), (80, 40, 20, 64))
