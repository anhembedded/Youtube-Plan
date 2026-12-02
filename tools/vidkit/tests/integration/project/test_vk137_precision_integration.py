"""Integration: `precision` and `dither` of a vignette through the scene file and `--info` (VK-137)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes


class TestVk137PrecisionIntegration(unittest.TestCase):
    def _run(self, effect) -> tuple[int, dict]:
        with tempfile.TemporaryDirectory() as tmp:
            return _frame(write_project(Path(tmp) / "VP-999_p", _scenes([{"fx": "FX-01", "picture": "VA-01"}, {"fx": "effect", "effects": [effect]}])), 0.5)

    def test_vk137_info_says_which_layer_uses_real_numbers(self):
        """VK-137: `--info` names the vignette's precision and dither; a plain vignette says nothing of them."""
        code, env = self._run({"name": "vignette", "amount": 0.5, "precision": "float", "dither": 1})
        self.assertEqual(code, 0)
        self.assertIn("precision=float dither=1", json.dumps(env["frames"][0]["layers"][1]))
        code, env = self._run("vignette")
        self.assertEqual(code, 0)
        self.assertNotIn("precision", json.dumps(env["frames"][0]["layers"][1]))

    def test_vk137_bad_dither_names_the_range(self):
        """VK-137: a dither of 5 is outside 0..2 and the error says so with a fix."""
        code, env = self._run({"name": "vignette", "dither": 5})
        self.assertNotEqual(code, 0)
        self.assertIn("between 0 and 2", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
