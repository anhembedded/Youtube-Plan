"""Integration: the `particles` layer through the real scene file, the pack table and `video-frame --info` (VK-133)."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.project.impl.cli import main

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

    def test_vk133_timeline_reads_niche_preset_without_changing_builtin(self):
        """A timeline uses niche-defined mist and still resolves the built-in dust preset."""
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            niche = repo / "Docs/Niches/AMN-13"
            niche.mkdir(parents=True)
            (niche / "pack.json").write_text(json.dumps({
                "schema": 1,
                "particle_presets": {"mist-test": {"count": 7, "alpha": 0.25}},
            }), encoding="utf-8")
            project = write_project(repo / "VP-999_particles", _scenes([
                {"fx": "particles", "preset": "mist-test", "seed": 5},
                {"fx": "particles", "preset": "dust", "seed": 6},
            ]))
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = main(["video-frame", str(project), "--repo", str(repo), "--at", "0.5",
                             "--info", "--no-image", "--json"])
            self.assertEqual(code, 0, output.getvalue())
            self.assertIn("particles mist-test count=7 seed=5", output.getvalue())
            self.assertIn("particles dust count=120 seed=6", output.getvalue())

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
