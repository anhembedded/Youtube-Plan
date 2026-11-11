import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageFont

from tests.fakes.doubles import SMALL, make_ctx, make_picture
from vidkit.core import PillowCanvas, PillowTextRenderer
from vidkit.fx import ImageLayer, MicroPush
from vidkit.niche import SingleObjectRequest, SingleObjectUseCase
from vidkit.scene import LayeredScene
from vidkit.scene import LayeredScene

GOLDEN = Path(__file__).parent / "golden"
ROOT = Path(__file__).resolve().parents[2]           # tools/vidkit


def golden_scene():
    """The scene the real command builds, from the real use case (not a hand-made copy)."""
    return SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "Short sword", "The Met", SMALL))


class TestRegressions(unittest.TestCase):
    def test_regression_translucent_text_leaves_no_hole(self):
        """Video 07 dong-son-short-sword-2026, timeline text "2,000+" (D-067 section 1): text with partial opacity punched holes in the frame.
        Here a 40 percent opaque caption is composited and every pixel must stay opaque."""
        canvas = PillowCanvas((200, 80), (30, 30, 30))
        canvas.composite(PillowTextRenderer().render((200, 80), "2,000+", ImageFont.load_default(40), (100, 40), alpha=102, stroke_width=2))
        self.assertTrue(all(p[3] == 255 for p in canvas.image.getdata()))

    def test_regression_font_found_from_other_working_directory(self):
        """The build on the owner's Windows machine did not find Be Vietnam Pro (SPEC VK-18). A fresh process started in an unrelated folder must
        still find the font: the lookup follows the location of the code, never the working directory."""
        code = "from vidkit.assets import FileFontSource; print(FileFontSource('BeVietnamPro').load(20).size)"
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, "-c", code], cwd=tmp, capture_output=True, text=True, env={**os.environ, "PYTHONPATH": str(ROOT)})
        self.assertEqual((run.returncode, run.stdout.strip()), (0, "20"), run.stderr)

    def test_regression_golden_mid_and_last_frame(self):
        """VK-29: frames 45 and 59 of the skeleton scene equal the stored golden frames exactly on this machine (past output stays the same),
        and the test can fail: a scene without the caption, without the source line, or without the push gives different frames."""
        scene = golden_scene()
        variants = {
            "caption": LayeredScene("SC-1", SMALL, scene.layers[:2]),
            "source line": LayeredScene("SC-1", SMALL, (scene.layers[0], scene.layers[2])),
            "push": LayeredScene("SC-1", SMALL, (ImageLayer(make_picture(), (0.0, 2.0), "The Met", MicroPush(0.0)),) + scene.layers[1:]),
        }
        for i in (45, 59):
            frame = scene.frame(SMALL.time_of(i), make_ctx()).convert("RGB")
            expected = Image.open(GOLDEN / f"frame_{i}.png").convert("RGB")
            self.assertEqual(frame.tobytes(), expected.tobytes(), f"frame {i} differs from the golden frame")
            for name, other in variants.items():
                self.assertNotEqual(other.frame(SMALL.time_of(i), make_ctx()).convert("RGB").tobytes(), expected.tobytes(), f"golden cannot see: {name}")
