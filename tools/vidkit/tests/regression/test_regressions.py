import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageFont

from tests.fakes.doubles import SMALL, make_ctx, make_picture
from tests.module.core.test_sampler import picture as sampler_picture, red_centroid
from vidkit.core import Crop, PaddedLanczosSampler, PillowCanvas, PillowTextRenderer, TextStyle
from vidkit.fx import ImageLayer, MicroPush
from vidkit.niche import SingleObjectRequest, SingleObjectUseCase
from vidkit.scene import LayeredScene

GOLDEN = Path(__file__).parent / "golden"
ROOT = Path(__file__).resolve().parents[2]           # tools/vidkit


def golden_scene():
    """The scene the real command builds, from the real use case (not a hand-made copy)."""
    return SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "Short sword", "The Met", SMALL))


class TestRegressions(unittest.TestCase):
    def test_regression_zoom_out_of_the_wide_view_does_not_shake(self):
        """Video 07 (D-067 section 1, VK-07, VK-48): the wide view drawn over a growing margin shook; the content now moves in even steps."""
        s, pic, xs = PaddedLanczosSampler(), sampler_picture(), []
        for i in range(12):
            xs.append(red_centroid(s.sample(pic, Crop(-30.0 * i, -20.0 * i, 100 + 40.0 * i), (100, 100)))[0])
        steps = [b - a for a, b in zip(xs, xs[1:])]
        self.assertLess(max(steps) - min(steps), 6.0, steps)

    def test_regression_camera_subpixel_push_has_no_jitter(self):
        """Video 07 (D-067 section 1, VK-04, VK-48): a push of 0.1 pixel per frame moved the picture a pixel at a time; now the content drifts steadily: no step near a whole pixel, and the total is 0.7 pixel."""
        from tests.module.core.test_sampler import soft_picture
        s, pic = PaddedLanczosSampler(), soft_picture()
        cs = [red_centroid(s.sample(pic, Crop(70 + 0.1 * i, 40.0, 100), (100, 100)))[0] for i in range(8)]
        steps = [a - b for a, b in zip(cs, cs[1:])]
        self.assertTrue(all(0 <= st < 0.3 for st in steps), steps)      # 8-bit rounding blurs a single step; a jump would be near 1
        self.assertAlmostEqual(cs[0] - cs[-1], 0.7, delta=0.1)

    def test_regression_translucent_text_leaves_no_hole(self):
        """Video 07 dong-son-short-sword-2026, timeline text "2,000+" (D-067 section 1): text with partial opacity punched holes in the frame.
        Here a 40 percent opaque caption is composited and every pixel must stay opaque."""
        canvas = PillowCanvas((200, 80), (30, 30, 30))
        canvas.composite(PillowTextRenderer().render((200, 80), "2,000+", ImageFont.load_default(40), (100, 40), TextStyle((255, 255, 255), 102, (20, 20, 20), 2)))
        self.assertTrue(all(p[3] == 255 for p in canvas.image.getdata()))

    def test_regression_font_found_from_other_working_directory(self):
        """The build on the owner's Windows machine did not find Be Vietnam Pro (SPEC VK-18). A fresh process started in an unrelated folder must
        still find the font: the lookup follows the location of the code, never the working directory."""
        code = "from vidkit.assets import FileFontSource; print(FileFontSource('BeVietnamPro').load(20).size)"
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, "-c", code], cwd=tmp, capture_output=True, text=True, env={**os.environ, "PYTHONPATH": str(ROOT)})
        self.assertEqual((run.returncode, run.stdout.strip()), (0, "20"), run.stderr)

    def test_regression_golden_mid_and_last_frame(self):
        """VK-29 (D-067 section 1, video 07 output must not drift): frames 45 and 59 of the skeleton scene equal the stored golden frames exactly on this machine (past output stays the same),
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


class TestKnownDefectsOfVideo07(unittest.TestCase):
    def test_regression_spotlight_stays_on_its_box_while_the_camera_moves(self):
        """Video 07 (2026-11-11 build, VK-06, VK-48): the spotlight was drawn at the box of the first camera position and drifted off the detail as the camera
        moved; at every second the patch inside the box as the camera shows it is brighter than the dimmed corner."""
        from PIL import ImageStat
        from tests.module.fx.test_effects import BOX, CAM, SPAN, drawn
        from vidkit.core import Rect
        from vidkit.fx import Spotlight
        layer = Spotlight(CAM, BOX, SPAN)
        for t in (1.5, 2.5, 3.5):
            m = CAM.transform_at(t).map_rect(Rect(*BOX))
            frame = drawn(layer, t)
            inside = ImageStat.Stat(frame.crop((round(m.x0) + 4, round(m.y0) + 4, round(m.x1) - 4, round(m.y1) - 4))).mean[0]
            corner = ImageStat.Stat(frame.crop((0, 0, 20, 20))).mean[0]
            self.assertGreater(inside, corner + 15, f"the bright patch is not on the box at {t} s")

    def test_regression_a_soft_open_join_never_shows_a_near_black_frame(self):
        """Video 07 (2026-11-11 build, VK-11, VK-48): the scene joins dipped to near-black frames; with the floor set, every frame of the join of two dark
        scenes stays at or above it."""
        from PIL import ImageStat
        from vidkit.core import Composition, PillowFrameBlender, SmoothStep
        from vidkit.fx import SoftOpen
        from vidkit.scene import Join, SequentialScene, Slot
        dark = Image.new("RGB", (64, 64), (40, 40, 40))
        ctx = make_ctx()
        from vidkit.fx import ImageLayer, MicroPush
        from vidkit.core import Picture
        pic = Picture(dark.convert("RGBA"), (40, 40, 40))
        comp = Composition(64, 64, 10, 3.0)
        a = LayeredScene("A", Composition(64, 64, 10, 2.0), (ImageLayer(pic, (0.0, 3.0), "s", MicroPush(0.0)),))
        b = LayeredScene("B", Composition(64, 64, 10, 2.0), (ImageLayer(pic, (0.0, 3.0), "s", MicroPush(0.0)),))
        seq = SequentialScene("Q", comp, [a, b], [Slot(0, 15), Slot(15, 15)], [Join(5, SoftOpen(PillowFrameBlender(), floor=(30, 30, 30)))], SmoothStep())
        lows = [ImageStat.Stat(seq.frame(i / 10, ctx).convert("L")).mean[0] for i in range(10, 20)]
        self.assertGreaterEqual(min(lows), 29.5)

    def test_regression_the_source_line_and_the_subtitles_are_never_in_the_same_place(self):
        """Video 07 (2026-11-11 build, VK-08, VK-48): a credit line was hidden under the subtitles; in the default layout the two never touch, and the overlap rule
        reports it when they do."""
        from vidkit.core import Composition, Rect
        from vidkit.fx import SourceLineLayer, SubtitleLayer
        from vidkit.qa import TextOverlapRule
        ctx, comp = make_ctx(), Composition(270, 480, 10, 3.0)
        cue = [(0.0, 3.0, "Look at the handle and not the blade")]
        apart = LayeredScene("SC-1", comp, (SourceLineLayer("Image: The Met", (0.0, 3.0)), SubtitleLayer(cue, (0.0, 3.0))))
        self.assertEqual(TextOverlapRule(ctx, step=0.5).check(apart), [])
        together = LayeredScene("SC-1", comp, (SourceLineLayer("Image: The Met", (0.0, 3.0)), SubtitleLayer(cue, (0.0, 3.0), bottom=0.07)))
        self.assertEqual(len(TextOverlapRule(ctx, step=0.5).check(together)) >= 1, True)
