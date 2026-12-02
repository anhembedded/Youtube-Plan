"""Integration: the `particles` layer through the real scene file, the pack table and `video-frame --info` (VK-133)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes

IMG = {"fx": "FX-01", "picture": "VA-01"}


class TestVk133ParticlesIntegration(unittest.TestCase):
    def _run(self, layer: dict, pack: dict | None = None):
        with tempfile.TemporaryDirectory() as tmp:
            scenes = _scenes([IMG, layer])
            if pack:
                scenes["pack"] = pack
            return _frame(write_project(Path(tmp) / "VP-999_h", scenes), 0.5)

    def test_vk133_info_reports_preset_count_and_seed(self):
        """VK-133: `--info` shows the preset, the count and the seed."""
        code, env = self._run({"fx": "particles", "preset": "snow", "count": 40, "seed": 9})
        self.assertEqual(code, 0)
        self.assertEqual(env["frames"][0]["layers"][1]["detail"], "particles snow count=40 seed=9")

    def test_vk133_a_preset_from_the_pack_is_used(self):
        """VK-133: a preset defined in `pack.particle_presets` is found by name with its own count."""
        code, env = self._run({"fx": "particles", "preset": "fog", "seed": 2}, {"particle_presets": {"fog": {"size": 30, "alpha": 0.2, "vy": 0.01, "count": 25}}})
        self.assertEqual(code, 0)
        self.assertIn("count=25", env["frames"][0]["layers"][1]["detail"])

    def test_vk133_too_many_particles_and_unknown_preset_fail_with_a_fix(self):
        """VK-133: a count over the ceiling and a typo each stop the build and name the fix."""
        code, env = self._run({"fx": "particles", "preset": "snow", "count": 900})
        self.assertNotEqual(code, 0)
        self.assertIn("500", json.dumps(env))
        code, env = self._run({"fx": "particles", "preset": "snw"})
        self.assertNotEqual(code, 0)
        self.assertIn("snow", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
