"""Unit tests for SceneInstrumenter."""
from __future__ import annotations

import unittest

from vidkit.core import Composition, Ctx, PillowCanvas, PillowCanvasFactory, Theme
from vidkit.render import MemoryLayerProfiler, MonotonicStopwatch, StandardSceneInstrumenter
from vidkit.scene import Join, LayeredScene, SequentialScene, Slot
from tests.fakes.doubles import FakeLayer


class TestSceneInstrumenter(unittest.TestCase):
    def test_instrumented_scene_produces_identical_pixels(self) -> None:
        """CR-1: Instrumenting a scene does not alter a single pixel."""
        comp = Composition(20, 20, 10, 0.2)
        lyr1 = FakeLayer()
        lyr2 = FakeLayer()
        sc1 = LayeredScene("SC-1", Composition(20, 20, 10, 0.1), (lyr1,))
        sc2 = LayeredScene("SC-2", Composition(20, 20, 10, 0.1), (lyr2,))
        seq = SequentialScene("Seq", comp, [sc1, sc2], [Slot(0, 1), Slot(1, 1)], [Join(0)], None)

        profiler = MemoryLayerProfiler()
        watch = MonotonicStopwatch()
        instrumenter = StandardSceneInstrumenter()
        timed_seq = instrumenter.instrument(seq, watch, profiler)

        ctx = Ctx(Theme(), None, None, None, PillowCanvasFactory())
        frame_orig_0 = seq.frame(0.0, ctx)
        frame_timed_0 = timed_seq.frame(0.0, ctx)
        self.assertEqual(frame_orig_0.tobytes(), frame_timed_0.tobytes())

        frame_orig_1 = seq.frame(0.1, ctx)
        frame_timed_1 = timed_seq.frame(0.1, ctx)
        self.assertEqual(frame_orig_1.tobytes(), frame_timed_1.tobytes())

        self.assertIn("FakeLayer", profiler.layer_timings())


if __name__ == "__main__":
    unittest.main()
