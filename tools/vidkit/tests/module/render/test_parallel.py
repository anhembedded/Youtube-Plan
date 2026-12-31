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
        ticks = []
        ctx.reporter.progress = lambda label, done, total=None, detail="": ticks.append((label, done, total))
        ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=4, report_every=5).render(scene(), ctx, RecordingEncoder(), None, Path(tempfile.gettempdir()) / "x.bin")
        self.assertIn(("SC-P", 5, 20), ticks)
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


class BoomLayer(FakeLayer):
    """Fails from 0.2 s on, in whatever process draws it."""

    def draw(self, canvas, t, ctx):
        if t >= 0.2:
            raise ValueError("boom at second %.1f" % t)
        super().draw(canvas, t, ctx)


class DieLayer(FakeLayer):
    """Kills the worker process that draws it."""

    def draw(self, canvas, t, ctx):
        import os
        os._exit(3)


class LazyFuture:
    def __init__(self, pool, fn, args):
        self.pool, self.fn, self.args, self.cancelled_flag, self.taken = pool, fn, args, False, False

    def result(self):
        self.taken = True
        self.pool.outstanding -= 1
        return self.fn(*self.args)

    def cancel(self):
        self.cancelled_flag = True
        return True


class InProcessPool:
    """Stands in for ProcessPoolExecutor: runs a chunk when its result is asked for, and counts chunks submitted but not yet taken."""
    instances = []

    def __init__(self, workers, mp_context=None, initializer=None, initargs=()):
        initializer(*initargs)
        self.outstanding, self.peak, self.futures = 0, 0, []
        InProcessPool.instances.append(self)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def submit(self, fn, *args):
        self.outstanding += 1
        self.peak = max(self.peak, self.outstanding)
        self.futures.append(LazyFuture(self, fn, args))
        return self.futures[-1]


class TestParallelBounds(unittest.TestCase):
    def test_chunks_in_flight_never_exceed_twice_the_workers(self):
        """VK-32: however long the video, at most 2 x workers chunks are submitted and not yet taken, so memory stays bounded (checked with a pool
        that counts them: 60 chunks, 3 workers, peak 6)."""
        from unittest import mock
        InProcessPool.instances.clear()
        with mock.patch("vidkit.render.impl.parallel_scene_renderer.ProcessPoolExecutor", InProcessPool):
            frames = render(ParallelSceneRenderer(FakeStopwatch(), workers=3, chunk=1), scene(frames=60))
        self.assertEqual((len(frames), InProcessPool.instances[0].peak), (60, 6))

    def test_pending_chunks_are_cancelled_when_one_fails(self):
        """VK-32, VK-42: when a chunk fails, the chunks still waiting are cancelled (not left to run for nothing)."""
        from unittest import mock
        InProcessPool.instances.clear()
        with mock.patch("vidkit.render.impl.parallel_scene_renderer.ProcessPoolExecutor", InProcessPool):
            with self.assertRaises(RenderError):
                render(ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=2), scene((BoomLayer((0.0, 2.0)),), frames=40))
        waiting = [f for f in InProcessPool.instances[0].futures if not f.taken]
        self.assertTrue(waiting)
        self.assertTrue(all(f.cancelled_flag for f in waiting))


class TestWorkerFailures(unittest.TestCase):
    def test_a_failing_frame_is_a_render_error_naming_the_scene_and_frames(self):
        """VK-42: an error inside a worker comes back as a RenderError with the scene, the frames and a fix, not as a bare ValueError."""
        with self.assertRaises(RenderError) as cm:
            render(ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=4), scene((BoomLayer((0.0, 2.0)),), frames=20))
        text = str(cm.exception)
        self.assertIn("SC-P", text)
        self.assertIn("frames", text)
        self.assertIn("boom", text)
        self.assertIn("one worker", text)

    def test_a_killed_worker_is_a_render_error_not_a_pool_traceback(self):
        """VK-42: a worker that dies (memory ran out, for example) gives a RenderError that says so and suggests fewer workers."""
        with self.assertRaises(RenderError) as cm:
            render(ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=4), scene((DieLayer((0.0, 2.0)),), frames=20))
        self.assertIn("worker process died", str(cm.exception))
        self.assertIn("fewer workers", str(cm.exception))

    def test_parallel_render_accepts_unpicklable_console_reporter(self):
        """Regression: ConsoleReporter holds TextIOWrapper handles; workers receive picklable NullReporter instead."""
        import dataclasses
        import io
        from vidkit.project import ConsoleReporter
        ctx = dataclasses.replace(make_ctx(), reporter=ConsoleReporter(stream=io.StringIO(), err_stream=io.StringIO()))
        enc = RecordingEncoder()
        with tempfile.TemporaryDirectory() as tmp:
            ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=3).render(scene(frames=6), ctx, enc, None, Path(tmp) / "cr.bin")
        self.assertEqual(len(enc.frames), 6)
