"""Integration: `depth`, `focus_depth`, `blur_max` and `tilt_deg` on a layer through the scene file and `--info` (VK-138)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes


class TestVk138DepthIntegration(unittest.TestCase):
    def _run(self, extra: dict):
        with tempfile.TemporaryDirectory() as tmp:
            return _frame(write_project(Path(tmp) / "VP-999_m", _scenes([{"fx": "FX-01", "picture": "VA-01", **extra}])), 0.5)

    def test_vk138_blur_follows_the_distance_from_the_focus(self):
        """VK-138: depth 1 against focus 0 gives the full `blur_max`; depth equal to the focus gives none; depth 0.5 gives half."""
        for extra, want in (({"depth": 1.0, "blur_max": 10}, "blur 10.0px"), ({"depth": 0.5, "blur_max": 10}, "blur 5.0px"), ({"depth": 0.3, "focus_depth": 0.3}, "blur 0.0px")):
            with self.subTest(extra):
                code, env = self._run(extra)
                self.assertEqual(code, 0)
                self.assertIn(want, env["frames"][0]["layers"][0]["detail"])

    def test_vk138_a_layer_without_depth_is_unchanged_and_a_wild_tilt_fails_with_a_fix(self):
        """VK-138: no key means no wrapper and no detail; a tilt of 90 degrees names the allowed range."""
        code, env = self._run({})
        self.assertEqual(code, 0)
        self.assertIsNone(env["frames"][0]["layers"][0].get("detail"))
        code, env = self._run({"tilt_deg": 90})
        self.assertNotEqual(code, 0)
        self.assertIn("between -60 and 60", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
