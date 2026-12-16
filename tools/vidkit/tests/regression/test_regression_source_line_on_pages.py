"""Regression: the source line covered the first text row of a document page (VK-48, VK-16)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageChops

from tests.fakes.doubles import make_ctx
from tests.module.project.test_video_builder import builder, make_project, scenes_file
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

    def test_regression_scene_source_none_not_rendered(self):
        """Video AMN-13 EP-06 Long S04a / Short S09 (preview review, 2026-12-16): setting scene-level `source: "none"` skipped SourceLineRule lint
        and entry_source_lines, yet _frame_layers emitted a literal "none" SourceLineLayer onto the frame."""
        data = scenes_file()
        data["scenes"][0]["source"] = "none"
        data["scenes"][0]["layers"] = [{"fx": "FX-01", "picture": "VA-01", "source": "none"}]
        with tempfile.TemporaryDirectory() as tmp:
            built = builder().build(make_project(Path(tmp), data))
        texts = [p.layer.text for p in built.scene.placed_layers() if p.scene_name == "SC-1" and isinstance(p.layer, SourceLineLayer)]
        self.assertEqual(texts, [])


if __name__ == "__main__":
    unittest.main()
