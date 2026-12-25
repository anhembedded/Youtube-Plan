import unittest
from PIL import Image
from vidkit.core import Crop, Picture
from vidkit.fx.impl.cinematic_depth import composite_depth
from tests.fakes.doubles import make_ctx


class TestCinematicDepth(unittest.TestCase):
    def test_alpha_and_order(self):
        base = Image.new("RGB", (8, 8), (20, 40, 60))
        red = Picture(Image.new("RGBA", (8, 8), (200, 0, 0, 255)), (0, 0, 0))
        green = Picture(Image.new("RGBA", (8, 8), (0, 200, 0, 128)), (0, 0, 0))
        out = composite_depth(base, ((red, 0, 1, "normal"), (green, 0, 1, "normal")),
                              Crop(0, 0, 8), (8, 8), 0, make_ctx())
        self.assertEqual(out.getpixel((4, 4)), (100, 100, 0))

    def test_screen_respects_alpha(self):
        base = Image.new("RGB", (8, 8), (30, 40, 50))
        clear = Picture(Image.new("RGBA", (8, 8), (255, 255, 255, 0)), (0, 0, 0))
        out = composite_depth(base, ((clear, 0, 1, "screen"),), Crop(0, 0, 8),
                              (8, 8), 0, make_ctx())
        self.assertEqual(out.getpixel((4, 4)), (30, 40, 50))

    def test_particle_before_foreground(self):
        base = Image.new("RGB", (8, 8), (0, 0, 0))
        bg = Picture(Image.new("RGBA", (8, 8), (0, 0, 0, 255)), (0, 0, 0))
        front = Picture(Image.new("RGBA", (8, 8), (0, 0, 200, 255)), (0, 0, 0))
        particle = Image.new("RGB", (8, 8), (255, 100, 0))
        out = composite_depth(base, ((bg, 0, 1, "normal"), (front, 0, 1, "normal")),
                              Crop(0, 0, 8), (8, 8), 1, make_ctx(), particle, 1)
        self.assertEqual(out.getpixel((4, 4)), (0, 0, 200))

    def test_moving_background_never_exposes_master(self):
        base = Image.new("RGB", (8, 8), (255, 0, 0))
        bg = Picture(Image.new("RGBA", (8, 8), (0, 0, 100, 255)), (0, 0, 0))
        out = composite_depth(base, ((bg, 24, 1, "normal"),), Crop(0, 0, 8),
                              (8, 8), 1, make_ctx())
        self.assertEqual(out.getpixel((0, 4)), (0, 0, 100))

    def test_bug_25d_01_transparent_subject_and_fg_reveal_background(self):
        """BUG-25D-01: alpha=0 pixels stay transparent through composite_depth."""
        base = Image.new("RGB", (8, 8), (0, 0, 0))
        bg = Picture(Image.new("RGBA", (8, 8), (40, 120, 200, 255)), (0, 0, 0))
        subject_img = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
        subject_img.putpixel((4, 4), (220, 50, 30, 255))
        fg_img = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
        out = composite_depth(
            base,
            ((bg, 0, 1, "normal"), (Picture(subject_img, (0, 0, 0)), 0, 1, "normal"),
             (Picture(fg_img, (0, 0, 0)), 0, 1, "normal")),
            Crop(0, 0, 8), (8, 8), 0, make_ctx(),
        )
        self.assertEqual(out.getpixel((1, 1)), (40, 120, 200))
        self.assertEqual(out.getpixel((4, 4)), (220, 50, 30))

    def test_per_layer_scale_from_to_diverges_from_center(self):
        base = Image.new("RGB", (20, 20), (0, 0, 0))
        bg = Picture(Image.new("RGBA", (20, 20), (10, 20, 30, 255)), (0, 0, 0))
        subject_img = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
        # Centered ring from x=6..13; scaling up at u=1 expands it outward.
        for x in range(6, 14):
            subject_img.putpixel((x, 10), (240, 200, 40, 255))
        subject = Picture(subject_img, (0, 0, 0))
        start = composite_depth(base, ((bg, 0, 1, "normal", 1.0, 1.0), (subject, 0, 1, "normal", 1.0, 1.25)),
                                Crop(0, 0, 20), (20, 20), 0, make_ctx(), u=0.0)
        end = composite_depth(base, ((bg, 0, 1, "normal", 1.0, 1.0), (subject, 0, 1, "normal", 1.0, 1.25)),
                              Crop(0, 0, 20), (20, 20), 0, make_ctx(), u=1.0)
        self.assertEqual(start.getpixel((5, 10)), (10, 20, 30))
        self.assertGreater(end.getpixel((5, 10))[0], 100)
