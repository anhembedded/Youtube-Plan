import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx, make_picture
from tests.module.scene.layer_contract import LayerContract
from vidkit.core import Composition, PillowCanvas, VidkitError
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

    def test_push_has_no_ceiling_unless_the_caller_sets_one(self):
        """D-076, FX-01: the tool accepts any speed; a channel that wants a ceiling (0.04 per second in CH-15) passes `max_dz`, and a push above it is
        an error with a fix. A pull (negative dz) is a push in reverse."""
        self.assertAlmostEqual(MicroPush(0.2).scale_at(1.0), 1.2)
        self.assertAlmostEqual(MicroPush(-0.03).scale_at(2.0), 0.94)
        with self.assertRaises(VidkitError) as cm:
            MicroPush(0.05, max_dz=0.04)
        self.assertIn("fix:", str(cm.exception))
        MicroPush(0.04, max_dz=0.04)

    def test_composition_change_reaches_every_real_layer(self):
        """VK-03: each real layer, drawn alone on two compositions, leaves its mark inside the band the theme gives it, scaled to the frame."""
        theme = make_ctx().theme
        bands = {"image": None, "caption": theme.title_y / 1920, "source": theme.source_y / 1920}
        for comp in (Composition(540, 960, 30, 2.0), Composition(270, 480, 30, 2.0)):
            layers = {"image": ImageLayer(make_picture(), (0.0, 2.0), "S"), "caption": TextLayer("Hi", (0.0, 2.0), fade=0),
                      "source": SourceLineLayer("S", (0.0, 2.0))}
            for name, layer in layers.items():
                frame = LayeredScene("SC-1", comp, (layer,)).frame(1.0, make_ctx())
                self.assertEqual(frame.size, comp.size)
                bg = frame.getpixel((0, 0))
                marked = [y for y in range(comp.height) if any(frame.getpixel((x, y)) != bg for x in range(comp.width))]
                self.assertTrue(marked, f"{name} left no mark on {comp.size}")
                if bands[name] is not None:
                    centre = (marked[0] + marked[-1]) / 2
                    self.assertAlmostEqual(centre, bands[name] * comp.height, delta=comp.height * 0.03, msg=f"{name} on {comp.size}")

    def test_image_layer_applies_the_push_to_the_rendered_picture(self):
        """FX-01: the picture is about 6 percent wider after two seconds (measured on the rendered pixels, not on the formula)."""
        def width_at(t):
            canvas = PillowCanvas((400, 800))
            ImageLayer(make_picture(rect=(100, 100, 300, 200), colour=(250, 0, 0)), (0.0, 2.0), "S").draw(canvas, t, make_ctx())
            xs = [x for x in range(400) if canvas.image.getpixel((x, 400))[0] > 200]
            return xs[-1] - xs[0] + 1
        self.assertAlmostEqual(width_at(2.0) / width_at(0.0), 1.06, delta=0.02)

    def test_image_padding_uses_backdrop_colour(self):
        """VK-07: the area around the picture is the picture's own backdrop colour."""
        pic = make_picture(backdrop=(143, 140, 142))
        canvas = PillowCanvas((100, 200), (0, 0, 0))
        ImageLayer(pic, (0.0, 2.0), "S").draw(canvas, 0.0, make_ctx())
        self.assertEqual(canvas.image.getpixel((0, 0)), (143, 140, 142, 255))
        self.assertEqual(canvas.image.getpixel((99, 199)), (143, 140, 142, 255))
