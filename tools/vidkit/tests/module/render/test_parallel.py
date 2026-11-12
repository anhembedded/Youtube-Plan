import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tests.fakes.doubles import FakeLayer, FakeStopwatch, RecordingEncoder, make_ctx
from vidkit.core import Composition
from vidkit.render import FrameSceneRenderer, ParallelSceneRenderer, RenderError
from vidkit.scene import FnLayer, LayeredScene


def scene(layers=None, frames=20):
    return LayeredScene("SC-P", Composition(40, 12, 30, frames / 30), layers or (FakeLayer((0.0, 2.0)),))


def render(renderer, sc):
    enc = RecordingEncoder()
    with tempfile.TemporaryDirectory() as tmp:
        renderer.render(sc, make_ctx(), enc, None, Path(tmp) / "o.bin")
    return enc.frames


class TestParallel(unittest.TestCase):
    def test_parallel_render_gives_the_same_bytes_in_the_same_order_as_sequential(self):
        """VK-32, VK-01: two worker processes and chunks of 3 frames give every frame, byte for byte and in order, as the sequential renderer does."""
        sequential = render(FrameSceneRenderer(FakeStopwatch()), scene())
        parallel = render(ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=3), scene())
        self.assertEqual(len(parallel), 20)
        self.assertEqual(parallel, sequential)

    def test_parallel_render_reports_progress_like_the_sequential_one(self):
        """VK-32: the progress and time-per-frame lines come from the parent process in both renderers."""
        ctx = make_ctx()
        ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=4, report_every=5).render(scene(), ctx, RecordingEncoder(), None, Path(tempfile.gettempdir()) / "x.bin")
        self.assertTrue(any("5/20 frames" in m for m in ctx.reporter.infos))
        self.assertTrue(any("ms per frame" in m for m in ctx.reporter.infos))

    def test_a_scene_that_cannot_be_pickled_is_a_render_error_with_a_fix(self):
        """VK-32, VK-42: a lambda inside a layer cannot go to a worker process; the error names the scene and says to use one worker or a class."""
        legacy = scene((FnLayer(lambda t: Image.new("RGB", (40, 12)), (0.0, 2.0)),))
        with self.assertRaises(RenderError) as cm:
            render(ParallelSceneRenderer(FakeStopwatch(), workers=2), legacy)
        self.assertIn("SC-P", str(cm.exception))
        self.assertIn("one worker", str(cm.exception))

    def test_parallel_renderer_rejects_bad_settings(self):
        for bad in ((0, 8), (2, 0)):
            with self.assertRaises(ValueError):
                ParallelSceneRenderer(FakeStopwatch(), *bad)
