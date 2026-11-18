"""Unit tests for MemoryLayerProfiler."""
from __future__ import annotations

import unittest

from vidkit.render import MemoryLayerProfiler


class TestMemoryLayerProfiler(unittest.TestCase):
    def test_layer_timings_aggregated_correctly(self) -> None:
        profiler = MemoryLayerProfiler()
        profiler.record_layer("ImageLayer", 0.02)
        profiler.record_layer("ImageLayer", 0.04)
        profiler.record_layer("TextLayer", 0.04)

        timings = profiler.layer_timings()
        self.assertIn("ImageLayer", timings)
        self.assertIn("TextLayer", timings)

        img = timings["ImageLayer"]
        self.assertEqual(img["calls"], 2.0)
        self.assertAlmostEqual(img["total_s"], 0.06)
        self.assertAlmostEqual(img["avg_ms"], 30.0)
        self.assertAlmostEqual(img["pct"], 60.0)

        txt = timings["TextLayer"]
        self.assertEqual(txt["calls"], 1.0)
        self.assertAlmostEqual(txt["total_s"], 0.04)
        self.assertAlmostEqual(txt["avg_ms"], 40.0)
        self.assertAlmostEqual(txt["pct"], 40.0)

    def test_frame_timings_and_conversion_stats(self) -> None:
        profiler = MemoryLayerProfiler()
        profiler.record_frame(0, 0.05)
        profiler.record_frame(1, 0.05)
        profiler.record_convert(0.005)
        profiler.record_convert(0.005)

        stats = profiler.frame_timings()
        self.assertEqual(stats["frames"], 2.0)
        self.assertAlmostEqual(stats["total_s"], 0.1)
        self.assertAlmostEqual(stats["avg_ms"], 50.0)
        self.assertAlmostEqual(stats["fps"], 20.0)
        self.assertAlmostEqual(stats["convert_total_s"], 0.01)
        self.assertAlmostEqual(stats["convert_avg_ms"], 5.0)


if __name__ == "__main__":
    unittest.main()
