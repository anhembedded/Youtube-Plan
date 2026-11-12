import tempfile
import unittest
from pathlib import Path


from tests.fakes.doubles import FakeLayer, FakeStopwatch, RecordingEncoder, make_ctx
from vidkit.core import Composition
from vidkit.render import FrameSceneRenderer
from vidkit.scene import LayeredScene


class TestRender(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "fake.bin"

    def _scene(self):
        return LayeredScene("SC-1", Composition(40, 12, 30, 1.0), (FakeLayer((0.0, 1.0)),))

    def test_two_renders_give_identical_frames(self):
        """VK-12 (part, same machine only): rendering twice yields the same bytes for every frame."""
        runs = []
        for _ in range(2):
            enc = RecordingEncoder()
            FrameSceneRenderer(FakeStopwatch()).render(self._scene(), make_ctx(), enc, None, self.out)
            runs.append(enc.frames)
        self.assertEqual(len(runs[0]), 30)
        self.assertEqual(runs[0], runs[1])

    def test_frame_alone_equals_frame_in_the_sequence(self):
        """VK-02, VK-01: frame 17 rendered alone equals frame 17 of the full render."""
        enc = RecordingEncoder()
        r = FrameSceneRenderer(FakeStopwatch())
        r.render(self._scene(), make_ctx(), enc, None, self.out)
        self.assertEqual(r.frame(self._scene(), 17, make_ctx()).convert("RGB").tobytes(), enc.frames[17])

    def test_a_run_of_frames_has_the_asked_count_and_matches_the_full_render(self):
        """VK-02: `frames(first, count)` gives exactly those frames (a second or two of the video), the same as in the full render."""
        enc, r = RecordingEncoder(), FrameSceneRenderer(FakeStopwatch())
        r.render(self._scene(), make_ctx(), enc, None, self.out)
        run = [f.convert("RGB").tobytes() for f in r.frames(self._scene(), make_ctx(), 10, 5)]
        self.assertEqual(run, enc.frames[10:15])

    def test_frames_outside_the_scene_are_refused(self):
        """VK-02: a frame or a run that leaves the scene is a ValueError, and so is a negative start."""
        r = FrameSceneRenderer(FakeStopwatch())
        for bad in (lambda: r.frame(self._scene(), 30, make_ctx()), lambda: r.frame(self._scene(), -1, make_ctx()),
                    lambda: r.frames(self._scene(), make_ctx(), 28, 5)):             # refused at the call, not at the first frame
            with self.assertRaises(ValueError):
                bad()

    def test_progress_and_time_per_frame_are_reported(self):
        """VK-32: a line every `report_every` frames with the rate, and a last line with the total time and the time per frame
        (the fake stopwatch advances 0.5 s per reading, so the numbers are known)."""
        ctx = make_ctx()
        FrameSceneRenderer(FakeStopwatch(0.5), report_every=10).render(self._scene(), ctx, RecordingEncoder(), None, self.out)
        text = "\n".join(ctx.reporter.infos)
        self.assertIn("10/30 frames", text)
        self.assertIn("20/30 frames", text)
        self.assertIn("frames/s", text)
        self.assertNotIn("30/30 frames", text)               # the last frame is reported once, in the summary line
        self.assertRegex(text, r"30 frames in [\d.]+ s, \d+ ms per frame")
