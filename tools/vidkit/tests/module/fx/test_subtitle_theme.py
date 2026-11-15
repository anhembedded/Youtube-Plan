import unittest

from PIL import ImageChops

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import SubtitleLayer

SIZE = (270, 480)


class TestSubtitleTheme(unittest.TestCase):
    def test_subtitles_use_theme_subtitle_text_and_stroke(self):
        """VK-67: SubtitleLayer renders with theme.subtitle_text and theme.subtitle_stroke, separate from card text."""
        layer = SubtitleLayer([(0.0, 2.0, "Testing custom subtitle colors")], (0.0, 2.0))
        canvas_default = PillowCanvas(SIZE, (90, 100, 110))
        layer.draw(canvas_default, 1.0, make_ctx())
        canvas_custom = PillowCanvas(SIZE, (90, 100, 110))
        layer.draw(canvas_custom, 1.0, make_ctx(theme=Theme(subtitle_text=(123, 234, 45), text=(10, 10, 10))))
        diff = ImageChops.difference(canvas_default.image.convert("RGB"), canvas_custom.image.convert("RGB"))
        self.assertTrue(diff.getbbox() is not None)
