"""Integration: `freeze`, `reverse` and `time_map` on a real clip through the scene file and `--info` (VK-134)."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes


def _film(path: Path) -> None:
    """Three seconds at 10 frames a second: one second each of red, green and blue."""
    inputs = []
    for colour in ("red", "green", "blue"):
        inputs += ["-f", "lavfi", "-i", f"color=c={colour}:s=96x64:r=10:d=1"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", "[0][1][2]concat=n=3:v=1:a=0", "-pix_fmt", "yuv420p", path.as_posix()], check=True, capture_output=True)


class TestVk134RemapIntegration(unittest.TestCase):
    def _run(self, extra: dict, at: float):
        with tempfile.TemporaryDirectory() as tmp:
            scenes = _scenes([{"fx": "FX-17", "clip": "VC-01", "span": [0, 3], **extra}])
            scenes["clips"] = {"VC-01": "VC-01_film.mp4"}
            root = write_project(Path(tmp) / "VP-999_i", scenes, seconds=3, assets={"VC-01": "VC-01_film.mp4"})
            _film(root / "VC-01_film.mp4")
            return _frame(root, at)

    def test_vk134_info_reports_the_clip_second_for_freeze_reverse_and_time_map(self):
        """VK-134: `--info` shows which clip second each map shows at the same scene time."""
        for extra, at, want in (({"freeze": 0.5}, 2.0, "clip 0.50s"), ({"reverse": True}, 0.5, "clip 2.50s"), ({"time_map": [[0, 0], [3, 1]]}, 1.5, "clip 0.50s")):
            with self.subTest(extra):
                code, env = self._run(extra, at)
                self.assertEqual(code, 0)
                self.assertIn(want, env["frames"][0]["layers"][0]["detail"])

    def test_vk134_two_maps_together_and_a_backwards_map_fail_with_a_fix(self):
        """VK-134: asking for two maps, or a map that runs backwards, stops the build and names the fix."""
        code, env = self._run({"freeze": 1.0, "reverse": True}, 0.5)
        self.assertNotEqual(code, 0)
        self.assertIn("keep only one", json.dumps(env))
        code, env = self._run({"time_map": [[0, 2], [1, 1]]}, 0.5)
        self.assertNotEqual(code, 0)
        self.assertIn("reverse", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
