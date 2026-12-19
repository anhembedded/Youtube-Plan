"""Module tests for the raster work done only where there is ink: it must give the same pixels as the whole-frame way (VK-01, EPIC-052A PF-1)."""
from __future__ import annotations

import random
import unittest

from PIL import Image, ImageDraw, ImageFilter

from vidkit.fx.impl.local_raster import blur_over_ink, outline_polygon

INK = (196, 154, 70, 78)


def reference(size, pts, width):
    image = Image.new("RGBA", size, (5, 6, 7, 9))
    ImageDraw.Draw(image).polygon(pts, outline=INK, width=width)
    return image


def local(size, pts, width):
    image = Image.new("RGBA", size, (5, 6, 7, 9))
    outline_polygon(image, pts, INK, width)
    return image


class TestOutlinePolygon(unittest.TestCase):
    def test_vk01_a_polygon_inside_the_frame_gives_the_same_pixels(self):
        """VK-01: floats, odd widths and a concave shape in the middle of the frame."""
        pts = [(100.5, 90.25), (180.0, 120.75), (150.1, 200.9), (120.0, 150.0), (90.3, 210.2)]
        for width in (2, 3, 6, 9):
            self.assertEqual(reference((300, 300), pts, width).tobytes(), local((300, 300), pts, width).tobytes(), width)

    def test_vk01_polygons_that_touch_cross_or_miss_the_edges_give_the_same_pixels(self):
        """VK-01: a box clipped by the frame edge, a polygon larger than the frame, and one entirely outside."""
        cases = [[(-20.5, 10.0), (40.0, -15.5), (35.0, 60.0)], [(250.0, 250.0), (320.0, 260.5), (299.5, 340.0)],
                 [(-50.0, -50.0), (400.0, -40.0), (390.0, 380.0), (-60.0, 370.0)], [(500.0, 500.0), (560.0, 510.0), (530.0, 590.0)],
                 [(10.0, 10.0), (11.0, 10.5), (10.5, 11.0)]]
        for pts in cases:
            for width in (2, 6):
                self.assertEqual(reference((300, 300), pts, width).tobytes(), local((300, 300), pts, width).tobytes(), (pts[0], width))

    def test_regression_polygon_outline_shifted_in_x_differs_in_pillow(self):
        """Incident, EPIC-052A review 2026-12-18: a tile cut in x as well as y changed one pixel for this polygon at widths 2 to 5 (Pillow's wide outline is not the same
        after a shift in x of 47 or more); the band keeps the full width and the pixels are the same."""
        pts = [(75.25, 187.0), (60.25, 76.5), (110.5, 157.5)]
        for width in (2, 3, 4, 5, 6):
            self.assertEqual(reference((300, 200), pts, width).tobytes(), local((300, 200), pts, width).tobytes(), width)

    def test_vk01_points_that_are_not_finite_are_left_to_pillow(self):
        """VK-01: a NaN or an infinity is drawn (or refused) by Pillow itself, as before, not by a crash in the band."""
        for bad in (float("nan"), float("inf")):
            a, b = Image.new("RGBA", (50, 50)), Image.new("RGBA", (50, 50))
            pts = [(bad, 1.0), (30.0, 4.0), (20.0, 40.0)]
            outcomes = []
            for image, draw in ((a, lambda im: ImageDraw.Draw(im).polygon(pts, outline=INK, width=2)), (b, lambda im: outline_polygon(im, pts, INK, 2))):
                try:
                    draw(image)
                    outcomes.append("ok")
                except Exception as e:  # noqa: BLE001 - the two must fail the same way
                    outcomes.append(type(e).__name__)
            self.assertEqual(outcomes[0], outcomes[1])
            self.assertEqual(a.tobytes(), b.tobytes())

    def test_vk01_many_random_polygons_give_the_same_pixels(self):
        """VK-01: 60 random polygons of 3 to 12 points, widths 2 to 8, the frame 400x250."""
        rng = random.Random(52)
        for _ in range(60):
            pts = [(rng.uniform(-40, 440), rng.uniform(-40, 290)) for _ in range(rng.randint(3, 12))]
            width = rng.randint(2, 8)
            self.assertEqual(reference((400, 250), pts, width).tobytes(), local((400, 250), pts, width).tobytes())

    def test_vk01_width_one_and_no_points_follow_pillow(self):
        """VK-01: a width of 1 is Pillow's own path; an empty point list is what Pillow does with it."""
        pts = [(10.5, 10.5), (60.0, 20.0), (30.0, 70.0)]
        self.assertEqual(reference((100, 100), pts, 1).tobytes(), local((100, 100), pts, 1).tobytes())
        image = Image.new("RGBA", (10, 10))
        before = image.tobytes()
        try:
            outline_polygon(image, [], INK, 4)
        except (ValueError, TypeError):
            return
        self.assertEqual(image.tobytes(), before)


class TestBlurOverInk(unittest.TestCase):
    def blurred(self, layer, radius):
        base = Image.new("RGBA", layer.size, (13, 18, 24, 255))
        cut = blur_over_ink(layer, radius)
        if cut is not None:
            base.alpha_composite(cut[0], dest=cut[1])
        return base

    def whole(self, layer, radius):
        base = Image.new("RGBA", layer.size, (13, 18, 24, 255))
        base.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius)))
        return base

    def test_vk01_ink_in_the_middle_at_the_edge_and_in_a_corner_gives_the_same_pixels(self):
        """VK-01: the cut is clipped by the frame, so an edge or a corner behaves as the whole frame does."""
        for radius in (2, 5, 16, 46):
            for spot in ((150, 100), (0, 0), (299, 199), (3, 100), (150, 0)):
                layer = Image.new("RGBA", (300, 200))
                ImageDraw.Draw(layer).ellipse((spot[0] - 9, spot[1] - 6, spot[0] + 9, spot[1] + 6), fill=(196, 154, 70, 200))
                self.assertEqual(self.whole(layer, radius).tobytes(), self.blurred(layer, radius).tobytes(), (radius, spot))

    def test_vk01_a_layer_with_ink_everywhere_gives_the_same_pixels(self):
        """VK-01: the cut is the whole frame when the ink fills it."""
        layer = Image.new("RGBA", (120, 90), (34, 39, 46, 255))
        ImageDraw.Draw(layer).rectangle((10, 10, 60, 40), fill=(196, 154, 70, 78))
        self.assertEqual(self.whole(layer, 5).tobytes(), self.blurred(layer, 5).tobytes())

    def test_vk01_a_layer_with_no_ink_has_nothing_to_composite(self):
        """VK-01: a transparent layer returns `None`, which is what its blur would add."""
        self.assertIsNone(blur_over_ink(Image.new("RGBA", (50, 50)), 4))

    def test_vk01_the_cut_is_smaller_than_the_frame_for_small_ink(self):
        """EPIC-052A: the point of the cut: small ink on a big frame is blurred on a small piece."""
        layer = Image.new("RGBA", (1000, 1000))
        layer.putpixel((500, 500), (1, 2, 3, 255))
        cut, corner = blur_over_ink(layer, 5)
        self.assertEqual((cut.size, corner), ((49, 49), (476, 476)))


if __name__ == "__main__":
    unittest.main()
