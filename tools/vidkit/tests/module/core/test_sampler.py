import unittest

from PIL import Image, ImageDraw, ImageFilter

from vidkit.core import Crop, PaddedLanczosSampler, Picture


def picture(w=300, h=200, backdrop=(143, 140, 142), mark=(60, 40, 120, 80)):
    img = Image.new("RGBA", (w, h), backdrop + (255,))
    ImageDraw.Draw(img).rectangle(mark, fill=(255, 0, 0, 255))
    return Picture(img, backdrop)


def soft_picture():
    """A picture whose red marker has soft edges, so its centre of mass moves in proportion to a sub-pixel shift."""
    img = Image.new("RGB", (300, 200), (143, 140, 142))
    mark = Image.new("RGB", (300, 200), (143, 140, 142))
    ImageDraw.Draw(mark).rectangle((90, 60, 150, 100), fill=(255, 0, 0))
    return Picture(Image.blend(img, mark.filter(ImageFilter.GaussianBlur(8)), 1.0).convert("RGBA"), (143, 140, 142))


def red_centroid(frame):
    """Centre of mass of the redness (red minus green) of the frame, in pixels: sensitive to a fraction of a pixel."""
    total = sx = sy = 0.0
    for y in range(frame.height):
        for x in range(frame.width):
            r, g, _, _ = frame.getpixel((x, y))
            w = max(0, r - g - 3)
            total, sx, sy = total + w, sx + w * (x + 0.5), sy + w * (y + 0.5)
    return (sx / total, sy / total)


class TestSampler(unittest.TestCase):
    def test_sampler_pads_with_backdrop_colour_and_flattens_alpha(self):
        """VK-07: outside the picture is the picture's backdrop colour; a picture with alpha is laid on that colour, so the frame is opaque."""
        img = Image.new("RGBA", (50, 50), (255, 0, 0, 100))
        frame = PaddedLanczosSampler().sample(Picture(img, (10, 20, 30)), Crop(-25, -25, 100), (100, 100))
        self.assertEqual(frame.getpixel((2, 2)), (10, 20, 30, 255))
        centre = frame.getpixel((50, 50))
        self.assertEqual(centre[3], 255)
        self.assertGreater(centre[0], 10)                              # red laid over the backdrop, not left transparent

    def test_sampler_is_subpixel_exact(self):
        """VK-04: moving the crop by 0.25 pixel moves the marker by 0.25 pixel of the frame, at scale 1 and at scale 2."""
        pic, s = soft_picture(), PaddedLanczosSampler()
        for width, frame_w in ((100, 100), (100, 200)):
            scale = frame_w / width
            c0 = red_centroid(s.sample(pic, Crop(70.0, 40.0, width), (frame_w, frame_w)))
            c1 = red_centroid(s.sample(pic, Crop(70.25, 40.0, width), (frame_w, frame_w)))
            self.assertAlmostEqual(c0[0] - c1[0], 0.25 * scale, delta=0.08)

    def test_sampler_output_does_not_depend_on_call_history(self):
        """VK-01, VK-12: the same request gives the same bytes after other requests, after eviction, and on a fresh sampler."""
        pic = picture()
        wanted = Crop(-300.0, -200.0, 900.0)                           # reaches far past the picture: needs a margin
        fresh = PaddedLanczosSampler().sample(pic, wanted, (90, 60)).tobytes()
        s = PaddedLanczosSampler(max_cached=2)
        for crop in (Crop(10, 10, 100), Crop(-700, -500, 1800), Crop(-5, -5, 50), Crop(0, 0, 3000)):
            s.sample(pic, crop, (90, 60))
        self.assertEqual(s.sample(pic, wanted, (90, 60)).tobytes(), fresh)
        self.assertEqual(s.sample(pic, wanted, (90, 60)).tobytes(), fresh)

    def test_sampler_cache_is_per_instance_and_bounded(self):
        a, b = PaddedLanczosSampler(max_cached=2), PaddedLanczosSampler(max_cached=2)
        for i in range(6):
            a.sample(picture(), Crop(0, 0, 100 + i), (50, 50))
        self.assertLessEqual(len(a._cache), 2)
        self.assertEqual(len(b._cache), 0)

    def test_view_outside_the_image_does_not_shake(self):
        """VK-07, regression of the old zoom-out: a zoom out from a close view to a wider one shifts the content smoothly, step by step."""
        pic, s = picture(), PaddedLanczosSampler()
        xs = []
        for i in range(9):
            width = 100 + 25 * i
            c = s.sample(pic, Crop(-i * 12.5, -i * 8.0, width), (100, 100))
            xs.append(red_centroid(c)[0])
        steps = [b - a for a, b in zip(xs, xs[1:])]
        self.assertTrue(all(abs(st) < 8 for st in steps), steps)


class TestSamplerAgreesWithCamera(unittest.TestCase):
    def test_transform_at_matches_the_sampler_output(self):
        """VK-06: the marker's pixel in the sampled frame is where the camera's transform says, at every reduction factor (crop width 100 to 2400)."""
        from vidkit.core import Affine, SmoothStep, FocusCropPlanner, PlannedCameraFactory, CameraBox, CameraKey
        pic, s = soft_picture(), PaddedLanczosSampler()
        planner = FocusCropPlanner(0.5, 100)
        for ch in (100, 300, 700, 1500, 2400):
            cam = PlannedCameraFactory(planner, SmoothStep()).build([CameraKey(0.0, CameraBox(120, 80, ch))], pic.image.size, (100, 100))
            frame = s.sample(pic, cam.crop_at(0.0), (100, 100))
            ex, ey = cam.transform_at(0.0).apply_point(120, 80)             # centre of the marker in picture pixels
            if 0 <= ex < 100 and 0 <= ey < 100:
                got = red_centroid(frame)
                self.assertAlmostEqual(got[0], ex, delta=1.2, msg=f"x at height {ch}")
                self.assertAlmostEqual(got[1], ey, delta=1.2, msg=f"y at height {ch}")

    def test_wide_crop_larger_than_the_picture_with_reduction_keeps_backdrop_and_picture(self):
        """VK-07: a view 8 times wider than the picture (reduce factor above 1) shows the picture small and the backdrop all around."""
        pic = picture()
        frame = PaddedLanczosSampler().sample(pic, Crop(-1050, -700, 2400), (100, 100))
        self.assertEqual(frame.getpixel((1, 1)), (143, 140, 142, 255))
        self.assertEqual(frame.getpixel((98, 98)), (143, 140, 142, 255))
        self.assertTrue(any(frame.getpixel((x, y))[0] > 200 for x in range(100) for y in range(100)))

    def test_cache_size_must_be_positive(self):
        with self.assertRaises(ValueError):
            PaddedLanczosSampler(max_cached=0)
