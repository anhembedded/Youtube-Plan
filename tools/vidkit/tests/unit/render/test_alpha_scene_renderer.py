"""VK-140: the RGBA renderer keeps the alpha channel and reports how much of it is clear."""
import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx
from vidkit.core import Composition, TransparentCanvasFactory
from vidkit.render import AlphaSceneRenderer, MonotonicStopwatch
from vidkit.scene import LayeredScene


class TestVk140AlphaRenderer(unittest.TestCase):
    def test_vk140_empty_scene_is_fully_transparent_and_rgba(self):
        """VK-140: a scene with no layer on a transparent canvas gives RGBA frames, all clear."""
        scene = LayeredScene("S", Composition(8, 8, 10, 0.3), ())
        ctx = make_ctx()
        ctx = type(ctx)(ctx.theme, ctx.fonts, ctx.reporter, ctx.text, TransparentCanvasFactory())
        r = AlphaSceneRenderer(MonotonicStopwatch())
        raws = list(r._raw(scene, ctx))
        self.assertEqual((len(raws), len(raws[0])), (3, 8 * 8 * 4))
        self.assertEqual((r.transparent_share, r.first_alpha_min), (1.0, 0))
        self.assertEqual(Image.frombytes("RGBA", (8, 8), raws[0]).getpixel((1, 1)), (0, 0, 0, 0))

    def test_vk140_transparent_factory_ignores_the_background(self):
        """VK-140: `create` with a background colour still gives a clear canvas."""
        self.assertEqual(TransparentCanvasFactory().create((2, 2), (5, 5, 5)).image.getpixel((0, 0))[3], 0)


if __name__ == "__main__":
    unittest.main()
