import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import Crop, ImageSampler, PaddedLanczosSampler, PillowCanvas
from vidkit.fx import ImageLayer, MicroPush

SIZE = (270, 480)


class RecordingSampler(ImageSampler):
    """Keeps the crop it is asked for and returns a flat opaque frame."""

    def __init__(self):
        self.crops = []

    def sample(self, picture, crop, frame_size):
        self.crops.append((crop, frame_size))
        return Image.new("RGBA", frame_size, (7, 8, 9, 255))


def draw(layer, t=0.0):
    canvas = PillowCanvas(SIZE, (10, 10, 10))
    layer.draw(canvas, t, make_ctx())
    return canvas.image.convert("RGB")


class TestImageLayerSampler(unittest.TestCase):
    def test_with_a_sampler_the_frame_comes_from_the_crop_that_holds_the_fitted_picture(self):
        """VK-04, VK-07 (D-116: FX-01 was the only layer that skipped the accelerated sampler, 117 ms a frame): a 400 x 300 picture fitted into 270 x 480 is a crop 400 wide centred on the
        picture (its height follows the frame, 711 px, so it reaches past the picture top and bottom); the sampler's frame is the layer's frame."""
        sampler = RecordingSampler()
        image = draw(ImageLayer(make_picture(), (0.0, 4.0), "x", MicroPush(0.0), sampler))
        (crop, size), = sampler.crops
        self.assertEqual(size, SIZE)
        self.assertAlmostEqual(crop.left, 0.0, places=6)
        self.assertAlmostEqual(crop.width, 400.0, places=6)
        self.assertAlmostEqual(crop.top, 150 - 400 * 480 / 270 / 2, places=6)
        self.assertEqual(image.getpixel((135, 240)), (7, 8, 9))

    def test_a_push_shrinks_the_crop_in_step_with_the_zoom(self):
        """VK-04: at a zoom of 1.5 the crop is 1.5 times narrower and stays centred on the picture."""
        sampler = RecordingSampler()
        layer = ImageLayer(make_picture(), (0.0, 4.0), "x", MicroPush(0.5, max_zoom=1.5), sampler)
        draw(layer, 0.0)
        draw(layer, 5.0)
        (first, _), (last, _) = sampler.crops
        self.assertAlmostEqual(last.width * 1.5, first.width, places=6)
        self.assertAlmostEqual(last.left + last.width / 2, 200.0, places=6)

    def test_the_sampler_path_looks_like_the_warp_path(self):
        """VK-04: the two ways of drawing the same picture agree to a few levels of 255 on average and keep the backdrop colour around the picture."""
        pic = make_picture()
        a = draw(ImageLayer(pic, (0.0, 4.0), "x", MicroPush(0.0)))
        b = draw(ImageLayer(pic, (0.0, 4.0), "x", MicroPush(0.0), PaddedLanczosSampler()))
        raw_a, raw_b = a.tobytes(), b.tobytes()
        mean = sum(abs(x - y) for x, y in zip(raw_a, raw_b)) / len(raw_a)
        self.assertLess(mean, 3.0)
        self.assertEqual((b.getpixel((0, 0)), b.getpixel((135, 240))), (a.getpixel((0, 0)), a.getpixel((135, 240))))
