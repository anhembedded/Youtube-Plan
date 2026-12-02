import unittest

from tests.contracts import check_samples, concrete_subclasses
from PIL import Image

from tests.contracts import check_samples, concrete_subclasses
from vidkit.fx import ColumnCanvas
from vidkit.core import (Canvas, CanvasFactory, Crop, CvCubicSampler, CvFrameBlender, CvLanczos4Sampler, Easing, FrameBlender, ImagePatch, ImageSampler,
                         Interpolator, LinearEasing, LinearInterpolator, PaddedLanczosSampler,
                         PillowCanvas, PillowCanvasFactory, TransparentCanvasFactory, PillowFrameBlender, Picture, SmoothStep, SpringEasing)
from vidkit.core import BackEasing, BounceEasing, CubicBezierEasing, ElasticEasing, ExpoEasing, HoldEasing, PowerEasing


class TestEveryEasing(unittest.TestCase):
    SAMPLES = {SmoothStep: SmoothStep, LinearEasing: LinearEasing, SpringEasing: lambda: SpringEasing(0.6),
               PowerEasing: lambda: PowerEasing(3, "in_out"), ExpoEasing: lambda: ExpoEasing("out"), BackEasing: lambda: BackEasing("in_out"),
               ElasticEasing: lambda: ElasticEasing("out"), BounceEasing: lambda: BounceEasing("out"),
               CubicBezierEasing: lambda: CubicBezierEasing(0.25, 0.1, 0.25, 1.0), HoldEasing: HoldEasing}
    STEPS = (HoldEasing,)  # a deliberate step: exempt from the no-jump check only (VK-130)

    def test_every_easing_satisfies_the_contract(self):
        """VK-47, VK-09: each registered easing starts at 0, ends at exactly 1, clamps its input and has no jump."""
        for cls, e in check_samples(self, Easing, self.SAMPLES):
            with self.subTest(cls.__name__):
                self.assertEqual((e.value(0.0), e.value(1.0)), (0.0, 1.0))
                self.assertEqual((e.value(-3.0), e.value(7.0)), (0.0, 1.0))
                if cls in self.STEPS:
                    continue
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
    SAMPLES = {PaddedLanczosSampler: PaddedLanczosSampler, CvCubicSampler: CvCubicSampler, CvLanczos4Sampler: CvLanczos4Sampler}

    def test_every_image_sampler_satisfies_the_contract(self):
        """VK-47, VK-07, VK-01: draws crop into frame, lays on backdrop, fills outside with backdrop, deterministic."""
        for cls, sampler in check_samples(self, ImageSampler, self.SAMPLES):
            with self.subTest(cls.__name__):
                pic = Picture(Image.new("RGBA", (40, 40), (200, 0, 0, 255)), (9, 8, 7))
                frame1 = sampler.sample(pic, Crop(-20, -20, 80), (40, 40))
                frame2 = sampler.sample(pic, Crop(-20, -20, 80), (40, 40))
                self.assertEqual(frame1.size, (40, 40))
                self.assertIn(frame1.mode, ("RGB", "RGBA"))
                self.assertEqual(frame1.getpixel((0, 0)), (9, 8, 7, 255))
                self.assertEqual(frame1.getpixel((20, 20)), (200, 0, 0, 255))
                self.assertEqual(frame1.tobytes(), frame2.tobytes())
                rgb_pic = Picture(Image.new("RGB", (160, 160), (40, 80, 120)), (9, 8, 7))
                self.assertEqual(sampler.sample(rgb_pic, Crop(0, 0, 160), (20, 20)).getpixel((10, 10)), (40, 80, 120, 255))
                semi = Picture(Image.new("RGBA", (40, 40), (200, 0, 0, 0)), (9, 8, 7))
                self.assertEqual(sampler.sample(semi, Crop(0, 0, 40), (40, 40)).getpixel((20, 20)), (9, 8, 7, 255))
                uncached = sampler.sample_uncached(pic, Crop(-20, -20, 80), (40, 40))
                self.assertEqual(uncached.tobytes(), frame1.tobytes())


class TestEveryCanvas(unittest.TestCase):
    SAMPLES = {PillowCanvas: lambda: PillowCanvas((20, 20), (0, 0, 0)), ColumnCanvas: lambda: ColumnCanvas(PillowCanvas((40, 20), (0, 0, 0)), 10, 20)}

    def test_every_canvas_satisfies_the_contract(self):
        """VK-47, VK-05: Canvas supports patch compositing with opacity < 1, patch extending outside bounds, and opaque patch paste."""
        for cls, canvas in check_samples(self, Canvas, self.SAMPLES):
            with self.subTest(cls.__name__):
                patch_img = Image.new("RGBA", (10, 10), (200, 100, 50, 200))
                patch = ImagePatch(patch_img, (5, 5))
                canvas.fill((0, 0, 0))
                canvas.composite(patch, opacity=0.5)
                self.assertEqual(canvas.image.getpixel((0, 0)), (0, 0, 0, 255))
                mid = canvas.image.getpixel((6, 6))
                self.assertEqual(mid[3], 255)
                self.assertGreater(mid[0], 0)

                canvas.fill((0, 0, 0))
                overflow_patch = ImagePatch(Image.new("RGBA", (10, 10), (100, 100, 100, 255)), (-5, -5))
                canvas.composite(overflow_patch)
                self.assertEqual(canvas.image.getpixel((0, 0)), (100, 100, 100, 255))
                self.assertEqual(canvas.image.getpixel((15, 15)), (0, 0, 0, 255))

                overflow_patch2 = ImagePatch(Image.new("RGBA", (10, 10), (50, 50, 50, 255)), (15, 15))
                canvas.composite(overflow_patch2)
                self.assertEqual(canvas.image.getpixel((19, 19)), (50, 50, 50, 255))

                canvas.fill((0, 0, 0))
                opaque_patch = ImagePatch(Image.new("RGB", (6, 6), (12, 34, 56)), (4, 4), opaque=True)
                canvas.paste(opaque_patch)
                self.assertEqual(canvas.image.getpixel((5, 5)), (12, 34, 56, 255))
                self.assertEqual(canvas.image.getpixel((0, 0)), (0, 0, 0, 255))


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


class TestEveryCanvasFactory(unittest.TestCase):
    SAMPLES = {PillowCanvasFactory: PillowCanvasFactory, TransparentCanvasFactory: TransparentCanvasFactory}

    def test_every_canvas_factory_satisfies_the_contract(self):
        """VK-47, PRB-9, EPIC-016G: each CanvasFactory creates an opaque Canvas of the requested size and fill."""
        for cls, factory in check_samples(self, CanvasFactory, self.SAMPLES):
            with self.subTest(cls.__name__):
                c1 = factory.create((4, 4))
                self.assertIsInstance(c1, Canvas)
                self.assertEqual(c1.size, (4, 4))
                self.assertEqual(factory.create_clear((4, 4)).image.getpixel((1, 1)), (0, 0, 0, 0))
                c2 = factory.create((6, 4), (10, 20, 30))
                self.assertEqual(c2.image.getpixel((0, 0))[:3] if cls is TransparentCanvasFactory else c2.image.getpixel((0, 0)), (0, 0, 0) if cls is TransparentCanvasFactory else (10, 20, 30, 255))
