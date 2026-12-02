"""Unit tests for the run-time estimate: the arithmetic of `history`, and `none` without a matching build (D-191 3.7, D-195, VK-112)."""
from __future__ import annotations

import unittest
from types import SimpleNamespace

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


def _built(frames):
    return SimpleNamespace(scene=SimpleNamespace(composition=Composition(90, 160, 30, frames / 30)))


class TestRunEstimate(unittest.TestCase):
    def test_vk112_history_scales_each_phase_by_frames_and_render_also_by_workers(self):
        """VK-112: twice the frames doubles every phase; `render and encode` is also divided by the ratio of processes (4 before, 2 now: x2)."""
        history = _History({"frames": 30, "workers": 4, "phases": {"scene build": 1.0, "lint": 0.5, "render and encode": 10.0}})
        found = StandardRunEstimator().estimate(_built(60), "preview", "libx264", 2, history)
        self.assertEqual(history.asked, [("preview", "libx264", "90x160")])
        self.assertEqual((found.method, dict(found.parts)), ("history", {"scene build": 2.0, "lint": 1.0, "render and encode": 40.0}))
        self.assertAlmostEqual(found.seconds, 43.0)

    def test_vk112_without_a_matching_build_there_is_no_estimate(self):
        """VK-112, D-195: no history, or an entry that cannot be read: method `none`, no seconds, and the line says the build will give the time left."""
        for history in (None, _History(None), _History({"frames": 0, "workers": 1, "phases": {}})):
            with self.subTest(history=history):
                found = StandardRunEstimator().estimate(_built(30), "sample", "libx264", 2, history)
                self.assertEqual((found.method, found.seconds, found.to_dict()["seconds"]), ("none", None, None))
                self.assertIn("time left", found.line())

    def test_vk112_the_value_gives_the_json_key_and_the_printed_line(self):
        """VK-112: `to_dict` is the `estimate` key; `line` gives the seconds and the method."""
        value = RunEstimate(41.6, "history", (("lint", 1.0), ("render and encode", 40.6)))
        self.assertEqual(value.to_dict(), {"seconds": 41.6, "method": "history", "parts": {"lint": 1.0, "render and encode": 40.6}})
        self.assertEqual(value.line(), "estimate: about 42 s (history)")


if __name__ == "__main__":
    unittest.main()
