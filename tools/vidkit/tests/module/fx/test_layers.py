import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx, make_picture
from tests.module.scene.layer_contract import LayerContract
from vidkit.core import Composition, PillowCanvas
from vidkit.fx import ImageLayer, MicroPush, SourceLineLayer, TextLayer
from vidkit.scene import LayeredScene


class TestImageLayerContract(LayerContract, unittest.TestCase):
    def make_layer(self):
        return ImageLayer(make_picture(), (0.0, 2.0), "The Met")


class TestTextLayerContract(LayerContract, unittest.TestCase):
    def make_layer(self):
        return TextLayer("Caption", (0.0, 2.0))


class TestSourceLineContract(LayerContract, unittest.TestCase):
    def make_layer(self):
        return SourceLineLayer("The Met", (0.0, 2.0))


class TestFx(unittest.TestCase):
    def test_push_scale_grows_linearly_with_time(self):
        """FX-01, VK-04: zoom is 1.00 at the start and 1.06 after two seconds, with no rounding."""
        push = MicroPush(0.03)
        self.assertEqual((push.scale_at(0.0), round(push.scale_at(2.0), 6)), (1.0, 1.06))
        self.assertAlmostEqual(push.scale_at(0.5) - push.scale_at(0.25), 0.0075)

    def test_push_rejects_speed_above_the_ch15_ceiling(self):
        with self.assertRaises(ValueError):
            MicroPush(0.05)

    def test_composition_change_reaches_every_real_layer(self):
        """VK-03: the real image, caption and source-line layers follow the composition size."""
        for comp in (Composition(540, 960, 30, 2.0), Composition(270, 480, 30, 2.0)):
            layers = (ImageLayer(make_picture(), (0.0, 2.0), "S"), SourceLineLayer("S", (0.0, 2.0)), TextLayer("Hi", (0.0, 2.0), fade=0))
            frame = LayeredScene("SC-1", comp, layers).frame(1.0, make_ctx())
            self.assertEqual(frame.size, comp.size)
            rows = [y for y in range(comp.height) if any(frame.getpixel((x, y))[:3] != frame.getpixel((0, y))[:3] for x in range(comp.width))]
            self.assertTrue(rows, "the layers left no mark on the frame")

    def test_image_padding_uses_backdrop_colour(self):
        """VK-07: the area around the picture is the picture's own backdrop colour."""
        pic = make_picture(backdrop=(143, 140, 142))
        canvas = PillowCanvas((100, 200), (0, 0, 0))
        ImageLayer(pic, (0.0, 2.0), "S").draw(canvas, 0.0, make_ctx())
        self.assertEqual(canvas.image.getpixel((0, 0)), (143, 140, 142, 255))
        self.assertEqual(canvas.image.getpixel((99, 199)), (143, 140, 142, 255))
