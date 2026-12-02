"""Integration: the `warp` layer through the real scene file and `video-frame --info` (VK-136)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes

IMG = {"fx": "FX-01", "picture": "VA-01"}


class TestVk136WarpIntegration(unittest.TestCase):
    def _run(self, layer: dict, at: float = 0.5):
        with tempfile.TemporaryDirectory() as tmp:
            return _frame(write_project(Path(tmp) / "VP-999_k", _scenes([IMG, layer])), at)

    def test_vk136_info_reports_the_field_the_grid_and_the_amount_applied(self):
        """VK-136: `--info` names the field, its largest shift, the grid and how much is applied now."""
        code, env = self._run({"fx": "warp", "bend": 0.05, "grid": 6, "span": [0, 1]}, 0.5)
        self.assertEqual(code, 0)
        detail = env["frames"][0]["layers"][1]["detail"]
        self.assertIn("bend amount=0.05", detail)
        self.assertIn("grid 6", detail)
        self.assertIn("applied 0.50", detail)

    def test_vk136_pins_and_wave_build_and_two_kinds_together_fail_with_a_fix(self):
        """VK-136: pins and a wave each build; asking for two kinds, or none, names the fix."""
        self.assertEqual(self._run({"fx": "warp", "pins": [{"at": [0.5, 0.5], "to": [0.6, 0.5]}]})[0], 0)
        self.assertEqual(self._run({"fx": "warp", "wave": {"amplitude": 0.01}})[0], 0)
        code, env = self._run({"fx": "warp", "bend": 0.1, "wave": {}})
        self.assertNotEqual(code, 0)
        self.assertIn("exactly one", json.dumps(env))

    def test_vk136_grid_too_fine_fails_with_a_fix(self):
        """VK-136: a grid of 500 stops the build and gives the allowed range."""
        code, env = self._run({"fx": "warp", "bend": 0.1, "grid": 500})
        self.assertNotEqual(code, 0)
        self.assertIn("between 2 and 64", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
