"""Unit tests for StandardBenchmarkRunner (VK-79)."""
from __future__ import annotations

import unittest

from vidkit.core import Composition, Ctx, PillowCanvasFactory, Theme
from vidkit.render import StandardBenchmarkRunner, StandardSceneInstrumenter
from vidkit.scene import LayeredScene
from tests.fakes.doubles import FakeLayer, FakeStopwatch


class TestBenchmarkRunner(unittest.TestCase):
    """VK-79: Tests for StandardBenchmarkRunner."""
    def test_profile_frames_with_every_k(self) -> None:
        comp = Composition(10, 10, 10, 0.4)     # 4 frames: 0, 1, 2, 3
        scene = LayeredScene("SC-1", comp, (FakeLayer(),))
        watch = FakeStopwatch(step=0.1)
        runner = StandardBenchmarkRunner(watch, StandardSceneInstrumenter())

        ctx = Ctx(Theme(), None, None, None, PillowCanvasFactory())
        # Sample every 2nd frame -> frames 0, 2 (2 frames)
        res = runner.profile_frames(scene, ctx, every_k=2)

        self.assertEqual(res["frames_total"], 4)
        self.assertEqual(res["frames_sampled"], 2)
        self.assertEqual(res["every_k"], 2)
        self.assertIn("FakeLayer", res["layers"])
        self.assertGreater(res["draw_avg_ms"], 0.0)
        self.assertGreater(res["convert_avg_ms"], 0.0)


if __name__ == "__main__":
    unittest.main()
