import os
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageChops, ImageFont, ImageStat

from tests.fakes.doubles import SMALL, make_ctx, make_picture
from vidkit.assets import FileFontSource
from vidkit.core import PillowCanvas, PillowTextRenderer
from vidkit.fx import ImageLayer, SourceLineLayer, TextLayer
from vidkit.scene import LayeredScene

GOLDEN = Path(__file__).parent / "golden"
GOLDEN_TOLERANCE_MEAN = 2.0   # mean absolute difference per channel; provisional for the skeleton, fixed at EPIC-009R, only ever tightened


def golden_scene():
    layers = (ImageLayer(make_picture(), (0.0, 2.0), "The Met"), SourceLineLayer("The Met", (0.0, 2.0)), TextLayer("Short sword", (0.0, 2.0)))
    return LayeredScene("SC-1", SMALL, layers)


class TestRegressions(unittest.TestCase):
    def test_regression_translucent_text_leaves_no_hole(self):
        """Video 07 dong-son-short-sword-2026, timeline text "2,000+" (D-067 section 1): text with partial opacity punched holes in the frame.
        Here a 40 percent opaque caption is composited and every pixel must stay opaque."""
        canvas = PillowCanvas((200, 80), (30, 30, 30))
        canvas.composite(PillowTextRenderer().render((200, 80), "2,000+", ImageFont.load_default(40), (100, 40), alpha=102, stroke_width=2))
        self.assertTrue(all(p[3] == 255 for p in canvas.image.getdata()))

    def test_regression_font_found_from_other_working_directory(self):
        """The build on the owner's Windows machine did not find Be Vietnam Pro (SPEC VK-18): the lookup must not depend on the working directory."""
        old = os.getcwd()
        try:
            os.chdir(tempfile.mkdtemp())
            FileFontSource("BeVietnamPro").load(20)
        finally:
            os.chdir(old)

    def test_regression_golden_mid_and_last_frame(self):
        """VK-29: frames 45 and 59 of the skeleton scene match the stored golden frames (past output stays the same)."""
        scene = golden_scene()
        for i in (45, 59):
            frame = scene.frame(SMALL.time_of(i), make_ctx()).convert("RGB")
            expected = Image.open(GOLDEN / f"frame_{i}.png").convert("RGB")
            self.assertEqual(frame.size, expected.size)
            mean = sum(ImageStat.Stat(ImageChops.difference(frame, expected)).mean) / 3
            self.assertLessEqual(mean, GOLDEN_TOLERANCE_MEAN, f"frame {i} differs from the golden frame by {mean:.2f}")
