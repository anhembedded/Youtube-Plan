"""Unit tests for the run-time estimate: the arithmetic of `history` and of `sample` with fakes (D-191 3.7, VK-112)."""
from __future__ import annotations

import unittest
from types import SimpleNamespace

from tests.fakes.doubles import FakeStopwatch
from vidkit.core import Composition
from vidkit.project import RunEstimate, RunHistory, StandardRunEstimator


class _History(RunHistory):
    def __init__(self, entry):
        self.entry, self.asked = entry, []

    def latest(self, quality, encoder, size):
        self.asked.append((quality, encoder, size))
        return self.entry

    def append(self, entry):
        raise AssertionError("an estimate never writes")


class _Layer:
    def __init__(self, span, clips):
        self.span, self._clips = span, clips

    def footage_clips(self):
        return self._clips


class _Scene:
    def __init__(self, frames=30, layers=()):
        self.composition = Composition(90, 160, 30, frames / 30)
        self._layers = layers

    def placed_layers(self):
        return self._layers


class _Renderer:
    def __init__(self, watch):
        self.watch, self.drawn = watch, []

    def frame(self, scene, i, ctx):
        self.drawn.append(i)


class TestRunEstimate(unittest.TestCase):
    def test_vk112_history_scales_each_phase_by_frames_and_render_also_by_workers(self):
        """VK-112: twice the frames doubles every phase; `render and encode` is also divided by the ratio of processes (4 before, 2 now: x2)."""
        entry = {"frames": 30, "workers": 4, "phases": {"scene build": 1.0, "lint": 0.5, "render and encode": 10.0}}
        history = _History(entry)
        built = SimpleNamespace(scene=_Scene(60))
        found = StandardRunEstimator(FakeStopwatch()).estimate(built, None, None, "preview", "libx264", 2, {}, history)
        self.assertEqual(history.asked, [("preview", "libx264", "90x160")])
        self.assertEqual((found.method, dict(found.parts)), ("history", {"scene build": 2.0, "lint": 1.0, "render and encode": 40.0}))
        self.assertAlmostEqual(found.seconds, 43.0)

    def test_vk112_sample_draws_three_free_frames_and_leaves_unknown_phases_null(self):
        """VK-112: with no history, one warm-up frame and then three timed frames are drawn here (0.5 s each on the fake stopwatch; TASK-024); `render and encode` = mean x frames / workers;
        motion render and audio mix are `None`."""
        watch = FakeStopwatch()
        renderer = _Renderer(watch)
        found = StandardRunEstimator(watch).estimate(SimpleNamespace(scene=_Scene(30)), None, renderer, "sample", "libx264", 2, {"scene build": 1.0, "lint": 0.25}, _History(None))
        self.assertEqual((len(renderer.drawn), renderer.drawn[0]), (4, renderer.drawn[1]))
        self.assertEqual((found.method, dict(found.parts)), ("sample", {"scene build": 1.0, "lint": 0.25, "motion render": None, "audio mix": None, "render and encode": 7.5}))
        self.assertAlmostEqual(found.seconds, 8.75)

    def test_vk112_sample_never_draws_a_frame_a_motion_layer_covers(self):
        """VK-112: frames under a layer with footage are skipped (drawing them would start a motion render); all frames covered: `render and encode` is `None`."""
        watch = FakeStopwatch()
        renderer = _Renderer(watch)
        half = SimpleNamespace(offset=0, layer=_Layer((0.0, 0.5), ["clip"]))
        found = StandardRunEstimator(watch).estimate(SimpleNamespace(scene=_Scene(30, (half,))), None, renderer, "sample", "libx264", 1, {}, None)
        self.assertTrue(renderer.drawn and min(renderer.drawn) >= 15)
        whole = SimpleNamespace(offset=0, layer=_Layer((0.0, 1.0), ["clip"]))
        found = StandardRunEstimator(watch).estimate(SimpleNamespace(scene=_Scene(30, (whole,))), None, renderer, "sample", "libx264", 1, {}, None)
        self.assertIsNone(dict(found.parts)["render and encode"])

    def test_vk112_the_value_gives_the_json_key_and_the_printed_line(self):
        """VK-112: `to_dict` is the `estimate` key; `line` names what is not known yet."""
        value = RunEstimate(41.6, "sample", (("lint", 1.0), ("audio mix", None)))
        self.assertEqual(value.to_dict(), {"seconds": 41.6, "method": "sample", "parts": {"lint": 1.0, "audio mix": None}})
        self.assertEqual(value.line(), "estimate: about 42 s (sample); not known yet: audio mix")


if __name__ == "__main__":
    unittest.main()
