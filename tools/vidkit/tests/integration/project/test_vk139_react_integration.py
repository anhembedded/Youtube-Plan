"""Integration: `react` makes a layer pulse with the voice, read from the scene file through `--info` (VK-139)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import VOICE, write_project
from .test_vk128_parenting_integration import _frame, _scenes
from tests.unit.audio.test_vk139_envelope import write_wav


class TestVk139ReactIntegration(unittest.TestCase):
    def _project(self, tmp: str, extra: dict) -> Path:
        root = write_project(Path(tmp) / "VP-999_n", _scenes([{"fx": "FX-01", "picture": "VA-01", **extra}]))
        write_wav(root / VOICE, [(0.5, 1.0), (0.5, 0.2)], rate=16000)
        return root

    def test_vk139_layer_follows_the_voice_loudness(self):
        """VK-139: `--info` reports the loudness the layer follows: high in the loud half, low in the quiet half."""
        with tempfile.TemporaryDirectory() as tmp:
            root = self._project(tmp, {"react": {"to": "voice", "amount": 0.2}})
            levels = []
            for at in (0.25, 0.75):
                code, env = _frame(root, at)
                self.assertEqual(code, 0)
                levels.append(float(env["frames"][0]["layers"][0]["detail"].split()[-1]))
            self.assertGreater(levels[0], 0.9)
            self.assertLess(levels[1], 0.3)

    def test_vk139_same_audio_gives_the_same_frame(self):
        """VK-139: two runs over the same audio report the same detail."""
        with tempfile.TemporaryDirectory() as tmp:
            root = self._project(tmp, {"react": {"to": "voice", "amount": 0.2}})
            self.assertEqual(_frame(root, 0.3)[1]["frames"][0]["layers"][0]["detail"], _frame(root, 0.3)[1]["frames"][0]["layers"][0]["detail"])

    def test_vk139_missing_music_fails_with_a_fix(self):
        """VK-139: `react.to` music without a music file names the choices that exist."""
        with tempfile.TemporaryDirectory() as tmp:
            code, env = _frame(self._project(tmp, {"react": {"to": "music"}}), 0.3)
            self.assertNotEqual(code, 0)
            self.assertIn("voice", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
