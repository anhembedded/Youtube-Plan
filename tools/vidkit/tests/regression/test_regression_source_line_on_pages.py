"""Regression: the source line covered the first text row of a document page (VK-48, VK-16)."""
from __future__ import annotations

import unittest

from PIL import Image, ImageChops

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import SourceLineLayer

SIZE = (1920, 1080)
THEME = Theme(reference_width=1920, reference_height=1080, safe_left=150, safe_right=1770, source_y=56)


class TestSourceLineOnPages(unittest.TestCase):
    def test_regression_source_line_can_be_placed_below_the_first_text_row_of_a_page(self):
        """Video gulf-of-tonkin-1964 long/en, shots S48 to S51 and S64 (preview frames, 2026-11-21): a page whose first text row sits at the top of the frame had the source line drawn over it,
        because the line sat at the theme's `source_y` with no option. With `y` the line moves to the foot of the page and leaves the row (y 40 to 80) untouched."""
        page = Image.new("RGB", SIZE, (240, 236, 224))
        row = (200, 40, 1700, 80)
        page.paste((20, 20, 20), row)
        ctx = make_ctx(THEME)

        def inked(layer) -> Image.Image:
            canvas = PillowCanvas(SIZE, (0, 0, 0))
            canvas.paste(page, (0, 0))
            layer.draw(canvas, 1.0, ctx)
            return ImageChops.difference(canvas.image.convert("RGB"), page).convert("L").point(lambda v: 255 if v > 20 else 0)

        default = inked(SourceLineLayer("National Archives", (0.0, 4.0)))
        moved = inked(SourceLineLayer("National Archives", (0.0, 4.0), y=0.93))
        self.assertIsNotNone(default.crop(row).getbbox(), "the default line is expected to touch the row: this is the defect the option removes")
        self.assertIsNone(moved.crop(row).getbbox(), "the moved line still covers the first text row")
        self.assertIsNotNone(moved.getbbox())


if __name__ == "__main__":
    unittest.main()
