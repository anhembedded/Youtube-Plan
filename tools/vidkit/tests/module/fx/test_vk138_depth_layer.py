"""Module tests: depth-of-field blur and tilt of a wrapped layer (VK-138)."""
import unittest

from PIL import Image, ImageChops

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, PillowCanvasFactory, Span, VidkitError
from vidkit.fx import DepthLayer
from vidkit.scene import Layer, LayerKind


class _Stripes(Layer):
    """Black and white vertical stripes, so blur and tilt are easy to see."""
    calls = 0

    kind, source, text = LayerKind.IMAGE, "", ""
    span = Span(0.0, 2.0)

    def draw(self, canvas, t, ctx):
        type(self).calls += 1
        img = Image.new("RGBA", canvas.size, (0, 0, 0, 255))
        for x in range(0, canvas.size[0], 64):
            img.paste((255, 255, 255, 255), (x, 0, x + 32, canvas.size[1]))
        canvas.composite(img)


def _ctx():
    ctx = make_ctx()
    return type(ctx)(ctx.theme, ctx.fonts, ctx.camera if hasattr(ctx, "camera") else None, ctx.text, canvas_factory=PillowCanvasFactory()) if ctx.canvas_factory is None else ctx


def _render(layer) -> Image.Image:
    canvas = PillowCanvas((128, 128), (0, 0, 0))
    layer.draw(canvas, 0.5, _ctx())
    return canvas.image.convert("RGB")


def _contrast(img) -> int:
    """How much brighter the last white pixel before a stripe edge is than the first pixel after it (255 when sharp)."""
    return img.getpixel((31, 64))[0] - img.getpixel((32, 64))[0]


class TestVk138DepthLayer(unittest.TestCase):
    def test_vk138_in_focus_layer_is_not_blurred_and_blur_grows_with_distance(self):
        """VK-138: blur 0 keeps the stripes sharp; a larger blur lowers the contrast more."""
        sharp, soft, softer = (_contrast(_render(DepthLayer(_Stripes(), b))) for b in (0.0, 8.0, 40.0))
        self.assertEqual(sharp, 255)
        self.assertLess(soft, sharp)
        self.assertLess(softer, soft)

    def test_vk138_zero_blur_zero_tilt_equals_the_plain_layer(self):
        """VK-138: with nothing to do the wrapped picture equals the unwrapped one."""
        plain, wrapped = _render(_Stripes()), _render(DepthLayer(_Stripes(), 0.0))
        self.assertIsNone(ImageChops.difference(plain, wrapped).getbbox())

    def test_vk138_tilt_changes_the_picture_and_keeps_its_size(self):
        """VK-138: a tilt pinches the top; a negative tilt pinches the bottom, so the two differ."""
        up, down = _render(DepthLayer(_Stripes(), 0.0, 25.0)), _render(DepthLayer(_Stripes(), 0.0, -25.0))
        self.assertEqual(up.size, (128, 128))
        self.assertIsNotNone(ImageChops.difference(up, _render(_Stripes())).getbbox())
        self.assertIsNotNone(ImageChops.difference(up, down).getbbox())

    def test_vk138_out_of_range_values_name_the_fix_and_info_text_lists_depth_and_blur(self):
        """VK-138: a tilt past 60 degrees is refused; `detail_at` states depth, focus, blur and tilt."""
        with self.assertRaises(VidkitError) as cm:
            DepthLayer(_Stripes(), 1.0, 80.0)
        self.assertIn("between -60 and 60", cm.exception.fix)
        text = DepthLayer(_Stripes(), 6.0, 10.0, depth=0.5, focus=0.0).detail_at(0.0)
        self.assertEqual(text, "depth 0.5 focus 0 blur 6.0px tilt 10deg")


if __name__ == "__main__":
    unittest.main()
