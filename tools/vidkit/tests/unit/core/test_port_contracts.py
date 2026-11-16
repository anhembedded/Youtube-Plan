import unittest

from tests.contracts import check_samples, concrete_subclasses
from PIL import Image

from tests.contracts import check_samples, concrete_subclasses
from vidkit.core import (Crop, CvFrameBlender, CvLanczosSampler, Easing, FrameBlender, ImageSampler,
                         Interpolator, LinearEasing, LinearInterpolator, PaddedLanczosSampler,
                         PillowFrameBlender, Picture, SmoothStep, SpringEasing)


class TestEveryEasing(unittest.TestCase):
    SAMPLES = {SmoothStep: SmoothStep, LinearEasing: LinearEasing, SpringEasing: lambda: SpringEasing(0.6)}

    def test_every_easing_satisfies_the_contract(self):
        """VK-47, VK-09: each registered easing starts at 0, ends at exactly 1, clamps its input and has no jump."""
        for cls, e in check_samples(self, Easing, self.SAMPLES):
            with self.subTest(cls.__name__):
                self.assertEqual((e.value(0.0), e.value(1.0)), (0.0, 1.0))
                self.assertEqual((e.value(-3.0), e.value(7.0)), (0.0, 1.0))
                vals = [e.value(i / 1000) for i in range(1001)]
                self.assertLess(max(abs(b - a) for a, b in zip(vals, vals[1:])), 0.05)


class TestEveryInterpolator(unittest.TestCase):
    SAMPLES = {LinearInterpolator: LinearInterpolator}

    def test_every_interpolator_hits_both_ends(self):
        """VK-47, VK-09: blend(a, b, 0) is a and blend(a, b, 1) is b, for numbers and for tuples."""
        for cls, i in check_samples(self, Interpolator, self.SAMPLES):
            with self.subTest(cls.__name__):
                self.assertEqual((i.blend(2.0, 6.0, 0), i.blend(2.0, 6.0, 1)), (2.0, 6.0))
                self.assertEqual((i.blend((1, 2), (5, 10), 0), i.blend((1, 2), (5, 10), 1)), ((1, 2), (5, 10)))


class TestEveryFrameBlender(unittest.TestCase):
    SAMPLES = {PillowFrameBlender: PillowFrameBlender, CvFrameBlender: CvFrameBlender}

    def test_every_frame_blender_satisfies_the_contract(self):
        """VK-47, VK-11: each blender returns an opaque frame of the same size, hits both ends, and raises ValueError on mismatched sizes."""
        for cls, blender in check_samples(self, FrameBlender, self.SAMPLES):
            with self.subTest(cls.__name__):
                a = Image.new("RGBA", (10, 10), (10, 20, 30, 255))
                b = Image.new("RGBA", (10, 10), (100, 120, 140, 255))
                self.assertEqual(blender.blend(a, b, 0.0).size, (10, 10))
                self.assertEqual(blender.blend(a, b, 0.0).getpixel((0, 0)), (10, 20, 30, 255))
                self.assertEqual(blender.blend(a, b, 1.0).getpixel((0, 0)), (100, 120, 140, 255))
                mid = blender.blend(a, b, 0.5).getpixel((0, 0))
                self.assertTrue(all(ca <= cm <= cb for ca, cm, cb in zip((10, 20, 30), mid[:3], (100, 120, 140))))
                with self.assertRaises(ValueError):
                    blender.blend(a, Image.new("RGBA", (20, 20)), 0.5)


class TestEveryImageSampler(unittest.TestCase):
    SAMPLES = {PaddedLanczosSampler: PaddedLanczosSampler, CvLanczosSampler: CvLanczosSampler}

    def test_every_image_sampler_satisfies_the_contract(self):
        """VK-47, VK-07, VK-01: draws crop into frame, lays on backdrop, fills outside with backdrop, deterministic."""
        for cls, sampler in check_samples(self, ImageSampler, self.SAMPLES):
            with self.subTest(cls.__name__):
                pic = Picture(Image.new("RGBA", (40, 40), (200, 0, 0, 255)), (9, 8, 7))
                frame1 = sampler.sample(pic, Crop(-20, -20, 80), (40, 40))
                frame2 = sampler.sample(pic, Crop(-20, -20, 80), (40, 40))
                self.assertEqual(frame1.size, (40, 40))
                self.assertEqual(frame1.mode, "RGBA")
                self.assertEqual(frame1.getpixel((0, 0)), (9, 8, 7, 255))
                self.assertEqual(frame1.getpixel((20, 20)), (200, 0, 0, 255))
                self.assertEqual(frame1.tobytes(), frame2.tobytes())
                rgb_pic = Picture(Image.new("RGB", (160, 160), (40, 80, 120)), (9, 8, 7))
                self.assertEqual(sampler.sample(rgb_pic, Crop(0, 0, 160), (20, 20)).getpixel((10, 10)), (40, 80, 120, 255))
                semi = Picture(Image.new("RGBA", (40, 40), (200, 0, 0, 0)), (9, 8, 7))
                self.assertEqual(sampler.sample(semi, Crop(0, 0, 40), (40, 40)).getpixel((20, 20)), (9, 8, 7, 255))


class TestContractMechanism(unittest.TestCase):
    def test_an_implementation_without_a_sample_fails(self):
        """VK-47: a new easing that is not in SAMPLES is caught (the mechanism, shown on a throw-away class)."""
        class Ghost(Easing):
            def _shape(self, u):
                return u
        try:
            with self.assertRaises(AssertionError):
                check_samples(self, Easing, TestEveryEasing.SAMPLES, include_tests=True)
            self.assertIn(Ghost, concrete_subclasses(Easing))
        finally:
            del Ghost
            import gc
            gc.collect()

    def test_blender_has_one_implementation_with_a_sample(self):
        self.assertEqual(len(check_samples(self, FrameBlender, TestEveryFrameBlender.SAMPLES)), 2)
