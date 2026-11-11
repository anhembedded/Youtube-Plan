import unittest

from PIL import ImageFont

from vidkit.core import PillowCanvas, PillowTextRenderer


class TestTextAlpha(unittest.TestCase):
    def test_core_text_alpha_leaves_no_hole(self):
        """VK-05: translucent text composited on an opaque canvas keeps alpha 255 everywhere and leaves other pixels alone."""
        bg = (40, 50, 60)
        canvas = PillowCanvas((120, 60), bg)
        layer = PillowTextRenderer().render((120, 60), "Hole", ImageFont.load_default(30), (60, 30), alpha=100)
        canvas.composite(layer)
        px = list(canvas.image.getdata())
        self.assertTrue(all(p[3] == 255 for p in px))
        box = layer.getbbox()
        outside = [canvas.image.getpixel((x, y)) for x in range(120) for y in range(60) if not (box[0] <= x < box[2] and box[1] <= y < box[3])]
        self.assertTrue(all(p == bg + (255,) for p in outside))

    def test_canvas_rejects_layer_of_other_size(self):
        with self.assertRaises(ValueError):
            PillowCanvas((10, 10)).composite(PillowTextRenderer().render((5, 5), "a", ImageFont.load_default(8), (2, 2)))
