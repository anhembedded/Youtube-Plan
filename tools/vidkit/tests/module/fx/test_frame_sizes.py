import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import SourceLineLayer, TextLayer


def ink(layer, size, theme):
    canvas = PillowCanvas(size, (0, 0, 0))
    ctx = make_ctx(theme)
    layer.draw(canvas, 1.0, ctx)
    box = canvas.image.convert("L").point(lambda v: 255 if v > 40 else 0).getbbox()
    return box


class TestAnyFrameSize(unittest.TestCase):
    def test_text_layout_scales_from_the_theme_reference_not_from_literals(self):
        """D-076, VK-03: the same layers on a landscape frame, with a landscape reference in the theme, put the caption at the same relative place
        (title at 400/1920 of the height of a portrait reference, here 0.35 of a landscape one), centred, inside the frame."""
        portrait = Theme()
        landscape = Theme(reference_width=1920, reference_height=1080, title_y=378, source_y=60)
        a = ink(TextLayer("Hello", (0.0, 3.0), fade=0.0), (540, 960), portrait)
        b = ink(TextLayer("Hello", (0.0, 3.0), fade=0.0), (960, 540), landscape)
        for box, (w, h) in ((a, (540, 960)), (b, (960, 540))):
            self.assertAlmostEqual((box[0] + box[2]) / 2, w / 2, delta=3)
            self.assertTrue(0 <= box[1] and box[3] <= h)
        self.assertAlmostEqual((a[1] + a[3]) / 2 / 960, 400 / 1920, delta=0.03)
        self.assertAlmostEqual((b[1] + b[3]) / 2 / 540, 378 / 1080, delta=0.03)

    def test_source_line_stays_inside_any_frame(self):
        """D-076: the source line is inside the frame at a 16:9 size and at a square size."""
        for size, theme in (((960, 540), Theme(reference_width=1920, reference_height=1080, source_y=60)), ((600, 600), Theme(reference_width=1000, reference_height=1000, source_y=50))):
            box = ink(SourceLineLayer("Museum", (0.0, 3.0)), size, theme)
            self.assertIsNotNone(box)
            self.assertTrue(0 <= box[0] and box[2] <= size[0] and 0 <= box[1] and box[3] <= size[1], (size, box))
