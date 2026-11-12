import unittest

from tests.contracts import check_samples
from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import PillowCanvas
from vidkit.fx import ImageLayer, SourceLineLayer, TextLayer
from vidkit.scene import Layer

SPAN = (0.0, 3.0)
SAMPLES = {ImageLayer: lambda: ImageLayer(make_picture(), SPAN, "The Met"), TextLayer: lambda: TextLayer("Hello", SPAN),
           SourceLineLayer: lambda: SourceLineLayer("The Met", SPAN)}


class TestEveryLayer(unittest.TestCase):
    def test_every_layer_satisfies_the_contract(self):
        """VK-47, VK-16, VK-01: each registered layer has a known kind and a real span, an image layer names its source, and drawing at t
        keeps the canvas opaque and gives the same bytes when repeated on a fresh canvas."""
        ctx = make_ctx()
        for cls, layer in check_samples(self, Layer, SAMPLES):
            with self.subTest(cls.__name__):
                self.assertIn(layer.kind, ("image", "text", "source_line"))
                self.assertLess(layer.span[0], layer.span[1])
                if layer.kind == "image":
                    self.assertTrue(layer.source)
                shots = []
                for _ in range(2):
                    canvas = PillowCanvas((270, 480), (10, 20, 30))
                    layer.draw(canvas, 1.0, ctx)
                    shots.append(canvas.image.tobytes())
                    self.assertTrue(all(canvas.image.getpixel((x, y))[3] == 255 for x in range(0, 270, 9) for y in range(0, 480, 9)))
                self.assertEqual(shots[0], shots[1])
