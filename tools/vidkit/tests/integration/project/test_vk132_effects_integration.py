"""Integration: the `effect` layer through the real scene file and `video-frame --info` (VK-132)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes

IMG = {"fx": "FX-01", "picture": "VA-01"}


class TestVk132EffectsIntegration(unittest.TestCase):
    def _run(self, effect_layer: dict, at: float = 0.5):
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_g", _scenes([IMG, effect_layer]))
            return _frame(root, at)

    def test_vk132_info_lists_the_effects_with_their_numbers(self):
        """VK-132: `--info` shows each effect and its numbers."""
        code, env = self._run({"fx": "effect", "effects": ["vignette", {"name": "glow", "radius": 10}]})
        self.assertEqual(code, 0)
        detail = env["frames"][0]["layers"][1]["detail"]
        self.assertIn("vignette amount=0.4", detail)
        self.assertIn("glow radius=10", detail)

    def test_vk132_unknown_effect_fails_with_a_hint(self):
        """VK-132: a typo stops the build and names the nearest effect."""
        code, env = self._run({"fx": "effect", "effects": ["vignete"]})
        self.assertNotEqual(code, 0)
        self.assertIn("vignette", json.dumps(env))

    def test_vk132_missing_effects_list_names_the_fix(self):
        """VK-132: an effect layer with no list says how to add it."""
        code, env = self._run({"fx": "effect"})
        self.assertNotEqual(code, 0)
        self.assertIn("effects", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
