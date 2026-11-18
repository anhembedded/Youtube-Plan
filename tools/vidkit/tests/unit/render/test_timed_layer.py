"""Unit tests for TimedLayer."""
from __future__ import annotations

import unittest

from vidkit.core import Ctx, PillowCanvas, Theme
from vidkit.render import MemoryLayerProfiler, TimedLayer
from vidkit.scene import FnLayer
from tests.fakes.doubles import FakeLayer, FakeStopwatch


class TestTimedLayer(unittest.TestCase):
    def test_delegates_properties_and_measures_draw(self) -> None:
        profiler = MemoryLayerProfiler()
        watch = FakeStopwatch(step=0.25)
        layer = FakeLayer()
        timed = TimedLayer(layer, watch, profiler)

        self.assertEqual(timed.kind, layer.kind)
        self.assertEqual(timed.span, layer.span)
        self.assertEqual(timed.source, layer.source)
        self.assertEqual(timed.text, layer.text)
        self.assertEqual(timed.active(0.5), layer.active(0.5))

        canvas = PillowCanvas((10, 10), (0, 0, 0))
        ctx = Ctx(Theme(), None, None, None)
        timed.draw(canvas, 0.0, ctx)

        timings = profiler.layer_timings()
        self.assertIn("FakeLayer", timings)
        self.assertEqual(timings["FakeLayer"]["calls"], 1.0)
        self.assertAlmostEqual(timings["FakeLayer"]["total_s"], 0.25)


if __name__ == "__main__":
    unittest.main()
