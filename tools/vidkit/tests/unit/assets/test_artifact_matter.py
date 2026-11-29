"""VK-93: the cut-out keeps opaque pixels byte-equal, reports the mask and refuses an empty one."""
import unittest
from unittest.mock import patch

from PIL import Image, ImageChops

from tests.fakes.matting import BoxAlphaPredictor, PaintingEstimator
from vidkit.assets import AssetError, CutoutSettings, StandardArtifactMatter


def noise(size=(40, 30)):
    return Image.merge("RGB", [Image.effect_noise(size, 60) for _ in range(3)])


class TestArtifactMatter(unittest.TestCase):
    def cut(self, image, *boxes, soft=0, **settings):
        return StandardArtifactMatter(BoxAlphaPredictor(*boxes, soft=soft), PaintingEstimator()).cut(image, CutoutSettings(**settings))

    def test_opaque_pixels_are_the_photograph_and_only_soft_edges_are_recoloured(self):
        """VK-93, D-113: alpha 255 keeps the source RGB byte for byte; half-transparent pixels take the estimated colour."""
        src = noise()
        out = self.cut(src, (10, 8, 30, 22), soft=2)
        self.assertEqual(out.image.mode, "RGBA")
        inner = (10, 8, 30, 22)
        self.assertIsNone(ImageChops.difference(out.image.convert("RGB").crop(inner), src.crop(inner)).getbbox())
        self.assertEqual(out.image.getpixel((9, 10)), (1, 2, 3, 100))
        self.assertEqual(out.report.core_pixels, 20 * 14)
        self.assertEqual((out.report.parts, out.report.edges, out.report.box), (1, (), (10, 8, 30, 22)))

    def test_regression_a_nearly_opaque_interior_keeps_the_pixels_of_the_photograph(self):
        """VK-93: incident of 2026-11-29: birefnet-general gave 250 to 254 inside real museum objects, so about nine tenths of their pixels were recoloured."""
        class NearlyOpaque(BoxAlphaPredictor):
            def alpha(self, image):
                return super().alpha(image).point(lambda v: 252 if v == 255 else 3)
        src = noise()
        out = StandardArtifactMatter(NearlyOpaque((10, 8, 30, 22)), PaintingEstimator()).cut(src, CutoutSettings())
        inner = (10, 8, 30, 22)
        self.assertIsNone(ImageChops.difference(out.image.convert("RGB").crop(inner), src.crop(inner)).getbbox())
        self.assertEqual((out.report.core_pixels, out.report.soft, out.image.getpixel((0, 0))[3]), (280, 0.0, 0))
        with self.assertRaises(ValueError):
            CutoutSettings(opaque_from=4)

    def test_regression_pictures_whose_pixels_would_change_are_refused(self):
        """VK-93: incident of the 2026-11-29 review: a 16-bit scan came out all white and CMYK shifted, with exit 0."""
        see_through = Image.new("RGBA", (40, 30), (9, 9, 9, 120))
        for bad in (Image.new("I;16", (40, 30), 20000), Image.new("CMYK", (40, 30)), Image.new("F", (40, 30)), see_through):
            with self.assertRaises(AssetError, msg=bad.mode):
                self.cut(bad, (10, 8, 30, 22))
        grey = self.cut(Image.new("L", (40, 30), 77), (10, 8, 30, 22))
        self.assertEqual(grey.image.getpixel((15, 10)), (77, 77, 77, 255))
        self.assertEqual(self.cut(Image.new("RGBA", (40, 30), (9, 9, 9, 255)), (10, 8, 30, 22)).report.core_pixels, 280)

    def test_the_opaque_pixel_check_rejects_a_changed_pixel(self):
        """VK-93: the guard itself fails when an opaque pixel differs."""
        source = noise()
        changed = source.copy()
        changed.putpixel((3, 3), tuple(255 - v for v in source.getpixel((3, 3))))
        core = Image.new("L", source.size, 255)
        StandardArtifactMatter._check_core(source.convert("RGBA"), source, core)
        with self.assertRaises(AssetError):
            StandardArtifactMatter._check_core(changed.convert("RGBA"), source, core)

    def test_every_cut_runs_the_opaque_pixel_check(self):
        """VK-93: `cut` itself calls the guard on the picture it returns."""
        with patch.object(StandardArtifactMatter, "_check_core") as check:
            out = self.cut(noise(), (10, 8, 30, 22))
        self.assertEqual((check.call_count, check.call_args.args[0].size), (1, out.image.size))

    def test_erode_and_crop_margin(self):
        """VK-93: erosion pulls the edge in; the crop keeps the subject plus the margin and never leaves the frame."""
        src = noise()
        self.assertEqual(self.cut(src, (10, 8, 30, 22), erode_px=1).report.box, (11, 9, 29, 21))
        self.assertEqual(self.cut(src, (10, 8, 30, 22), crop_margin=3).image.size, (26, 20))
        self.assertEqual(self.cut(src, (0, 0, 20, 20), crop_margin=5).image.size, (25, 25))
        self.assertEqual(self.cut(src, (10, 8, 30, 22), soft=2, crop_margin=0).image.size, (24, 18))

    def test_report_warns_about_parts_edges_soft_haze_and_a_kept_background(self):
        """VK-93: the report names what a person must look at."""
        two = self.cut(noise(), (2, 2, 10, 10), (20, 15, 30, 25))
        self.assertEqual(two.report.parts, 2)
        self.assertIn("separate parts", " ".join(two.report.warnings))
        edge = self.cut(noise(), (5, 10, 25, 30))
        self.assertEqual(edge.report.edges, ("bottom",))
        self.assertIn("half transparent", " ".join(self.cut(noise(), (18, 13, 22, 17), soft=6).report.warnings))
        self.assertIn("background may be left", " ".join(self.cut(noise(), (0, 0, 40, 30)).report.warnings))

    def test_empty_mask_and_wrong_size_are_errors(self):
        """VK-93: an empty mask writes nothing; an adapter that returns another size is a defect."""
        with self.assertRaises(AssetError):
            self.cut(noise())

        class Small(BoxAlphaPredictor):
            def alpha(self, image):
                return Image.new("L", (2, 2), 255)
        with self.assertRaises(AssetError):
            StandardArtifactMatter(Small(), None).cut(noise(), CutoutSettings())
        with self.assertRaises(ValueError):
            CutoutSettings(erode_px=-1)


if __name__ == "__main__":
    unittest.main()
