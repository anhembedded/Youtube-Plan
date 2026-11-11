import statistics
import unittest

from PIL import Image

from vidkit.core import Affine, Composition, VidkitError


class TestAffine(unittest.TestCase):
    def test_affine_translate_keeps_float_position(self):
        """VK-04: a push of 0.1 pixel per frame moves the picture every frame, with no rounding."""
        bar = Image.new("RGBA", (40, 8), (0, 0, 0, 255))
        bar.paste((255, 255, 255, 255), (10, 0, 14, 8))
        centres = []
        for i in range(8):
            out = Affine.translate(0.1 * i, 0).warp(bar, (40, 8)).convert("L")
            px = [out.getpixel((x, 4)) for x in range(40)]
            centres.append(sum(x * v for x, v in enumerate(px)) / sum(px))
        steps = [b - a for a, b in zip(centres, centres[1:])]
        self.assertTrue(all(abs(s - 0.1) < 0.03 for s in steps), steps)

    def test_inverse_round_trip(self):
        a = Affine.scale(1.5, cx=3, cy=4).then(Affine.translate(2, -1))
        x, y = a.apply_point(5, 6)
        self.assertAlmostEqual(a.inverse().apply_point(x, y)[0], 5)
        self.assertAlmostEqual(a.inverse().apply_point(x, y)[1], 6)

    def test_singular_map_has_no_inverse(self):
        with self.assertRaises(ValueError):
            Affine(0, 0, 0, 0, 0, 0).inverse()


class TestShrink(unittest.TestCase):
    def test_shrinking_thin_stripes_does_not_alias(self):
        """A photo much larger than the frame must not shimmer: 1-pixel stripes shrunk by 0.36 average to a flat grey, not a moire."""
        stripes = Image.new("RGBA", (3000, 40), (0, 0, 0, 255))
        for x in range(0, 3000, 2):
            stripes.paste((255, 255, 255, 255), (x, 0, x + 1, 40))
        out = Affine.scale(0.36).warp(stripes, (1080, 20)).convert("L")
        spread = statistics.pstdev([out.getpixel((x, 5)) for x in range(1080)])
        self.assertLess(spread, 5.0, spread)


class TestShrinkPosition(unittest.TestCase):
    def test_shrunk_square_lands_where_the_map_says(self):
        """A white square shrunk by 2.5 or 4 and moved stays centred on `apply_point` of its centre (the block averaging must not shift it)."""
        for factor in (2.5, 4.0):
            img = Image.new("RGBA", (600, 600), (0, 0, 0, 255))
            img.paste((255, 255, 255, 255), (200, 250, 400, 350))
            m = Affine.scale(1 / factor).then(Affine.translate(37.5, 12.25))
            out = m.warp(img, (400, 300)).convert("L")
            px = [(x, y, out.getpixel((x, y))) for x in range(400) for y in range(300)]
            mass = sum(v for _, _, v in px)
            cx, cy = sum(x * v for x, _, v in px) / mass, sum(y * v for _, y, v in px) / mass
            ex, ey = m.apply_point(300, 300)
            self.assertAlmostEqual(cx + 0.5, ex, delta=0.4, msg=f"x at factor {factor}")
            self.assertAlmostEqual(cy + 0.5, ey, delta=0.4, msg=f"y at factor {factor}")


class TestComposition(unittest.TestCase):
    def test_unusable_compositions_are_refused_with_a_fix(self):
        for args in ((0, 1920, 30, 2.0), (1081, 1920, 30, 2.0), (1080, 1920, 0, 2.0), (1080, 1920, 30, 0.0), (1080, 1920, 30, 0.01)):
            with self.assertRaises(VidkitError) as cm:
                Composition(*args)
            self.assertIn("fix:", str(cm.exception))

    def test_composition_frame_count_and_time(self):
        """VK-03: two seconds at 30 fps are 60 frames and frame 45 is at 1.5 s."""
        c = Composition(1080, 1920, 30, 2.0)
        self.assertEqual((c.frames, c.time_of(45)), (60, 1.5))


class TestError(unittest.TestCase):
    def test_vidkit_error_carries_context(self):
        """VK-42: file, scene, second and the fix are in the message."""
        e = VidkitError("bad", file="a.png", scene="SC-2", second=1.25, fix="do x")
        for part in ("a.png", "SC-2", "1.25", "do x"):
            self.assertIn(part, str(e))
