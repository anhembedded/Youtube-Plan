import os
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.assets import AssetError, FileFontSource, FontNotFound, ImageStore, ImageTooLarge


class TestFonts(unittest.TestCase):
    def test_font_found_from_other_working_directory(self):
        """VK-18: the font is found whatever the working directory is."""
        old = os.getcwd()
        try:
            os.chdir(tempfile.mkdtemp())
            font = FileFontSource("BeVietnamPro").load(24, bold=True)
        finally:
            os.chdir(old)
        self.assertEqual(font.size, 24)

    def test_missing_font_error_names_searched_paths(self):
        """VK-18, VK-42: the error lists every place searched."""
        root = Path(tempfile.mkdtemp())
        with self.assertRaises(FontNotFound) as cm:
            FileFontSource("BeVietnamPro", roots=[root]).load(24)
        self.assertIn(str(root), str(cm.exception))
        self.assertIn("BeVietnamPro-Regular.ttf", str(cm.exception))


class TestImages(unittest.TestCase):
    def test_image_backdrop_colour_measured(self):
        """VK-07: the backdrop is the mean of the four corners."""
        d = Path(tempfile.mkdtemp())
        img = Image.new("RGB", (20, 20), (143, 140, 142))
        img.putpixel((10, 10), (0, 0, 0))
        img.save(d / "a.png")
        self.assertEqual(ImageStore().load(d / "a.png").backdrop, (143, 140, 142))

    def test_image_over_50mib_rejected_with_file_in_error(self):
        """VK-19, VK-42: a file over the limit is refused and named."""
        p = Path(tempfile.mkdtemp()) / "big.png"
        with open(p, "wb") as f:
            f.truncate(51 * 1024 * 1024)
        with self.assertRaises(ImageTooLarge) as cm:
            ImageStore().load(p)
        self.assertIn("big.png", str(cm.exception))

    def test_missing_image_is_an_asset_error(self):
        with self.assertRaises(AssetError):
            ImageStore().load(Path("/nonexistent/a.png"))
