import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from vidkit.assets import AssetError, FileFontSource, FontNotFound, ImageStore, ImageTooLarge


class TestFonts(unittest.TestCase):
    def test_font_found_in_an_explicit_root(self):
        """VK-18: the font is found under any root given, with the repository layout."""
        with tempfile.TemporaryDirectory() as root:
            fonts = Path(root) / "Docs" / "Resources" / "Fonts"
            fonts.mkdir(parents=True)
            shutil.copy(Path(__file__).resolve().parents[5] / "Docs" / "Resources" / "Fonts" / "BeVietnamPro-Bold.ttf", fonts)
            self.assertEqual(FileFontSource("BeVietnamPro", roots=[Path(root)]).load(24, bold=True).size, 24)

    def test_default_roots_find_the_repository_fonts(self):
        self.assertEqual(FileFontSource("BeVietnamPro").load(20).size, 20)

    def test_missing_font_error_names_searched_paths(self):
        """VK-18, VK-42: the error lists every place searched."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(FontNotFound) as cm:
                FileFontSource("BeVietnamPro", roots=[root]).load(24)
        self.assertIn(str(root), str(cm.exception))
        self.assertIn("BeVietnamPro-Regular.ttf", str(cm.exception))


class TestImages(unittest.TestCase):
    def test_size_reads_dimensions_without_decoding_pixels(self):
        """VK-07, VK-164: probing image sizes never loads the PNG raster."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "picture.png"
            Image.new("RGBA", (17, 29)).save(path)
            with patch("PIL.PngImagePlugin.PngImageFile.load", side_effect=AssertionError("pixel decode")):
                self.assertEqual(ImageStore().size(path), (17, 29))

    def test_image_backdrop_colour_measured(self):
        """VK-07: the backdrop is the mean of the four corners."""
        with tempfile.TemporaryDirectory() as tmp:
            img = Image.new("RGB", (20, 20), (143, 140, 142))
            img.putpixel((10, 10), (0, 0, 0))
            img.save(Path(tmp) / "a.png")
            self.assertEqual(ImageStore().load(Path(tmp) / "a.png").backdrop, (143, 140, 142))

    def test_image_over_the_cap_rejected_with_file_in_error(self):
        """VK-19, VK-42: a file over the cap given by the caller (here 50 MiB, the channel's) is refused and named; with no cap given, there is none (D-076)."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "big.png"
            with open(p, "wb") as f:
                f.truncate(51 * 1024 * 1024)
            with self.assertRaises(ImageTooLarge) as cm:
                ImageStore(50 * 1024 * 1024).load(p)
            self.assertIn("big.png", str(cm.exception))
            with self.assertRaises(AssetError) as other:                  # no cap: the size is not the reason to refuse (the zero-filled file is not an image)
                ImageStore().load(p)
            self.assertNotIsInstance(other.exception, ImageTooLarge)

    def test_unreadable_image_is_an_asset_error_naming_the_file(self):
        """VK-42: a text file called .png gives an AssetError, not a raw traceback."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "fake.png"
            p.write_text("not an image")
            with self.assertRaises(AssetError) as cm:
                ImageStore().load(p)
        self.assertIn("fake.png", str(cm.exception))

    def test_missing_image_is_an_asset_error(self):
        with self.assertRaises(AssetError):
            ImageStore().load(Path("/nonexistent/a.png"))
