"""Integration: every motion source of a layer is one transform, and a child follows all of it (VK-141, D-200)."""
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import VOICE, write_project
from .test_vk128_parenting_integration import _frame, _scenes
from tests.unit.audio.test_vk139_envelope import write_wav


class TestVk141TransformIntegration(unittest.TestCase):
    def test_vk141_child_follows_the_keys_and_the_react_of_its_parent(self):
        """VK-141: a label that follows a photo with `keys` and `react` is scaled by the voice as well as moved by the keys."""
        with tempfile.TemporaryDirectory() as tmp:
            photo = {"fx": "FX-01", "id": "photo", "picture": "VA-01", "keys": [{"t": 0.0, "x": 0.0}, {"t": 0.9, "x": 100.0}], "react": {"to": "voice", "amount": 0.5}}
            root = write_project(Path(tmp) / "VP-999_t", _scenes([photo, {"fx": "FX-01", "picture": "VA-01", "parent": "photo"}]))
            write_wav(root / VOICE, [(0.5, 1.0), (0.5, 0.0)], rate=16000)
            code, loud = _frame(root, 0.2)
            _, quiet = _frame(root, 0.7)
            self.assertEqual(code, 0)
            scale_loud = loud["frames"][0]["layers"][1]["transform"][2]
            scale_quiet = quiet["frames"][0]["layers"][1]["transform"][2]
            self.assertGreater(scale_loud, scale_quiet + 0.2)

    def test_vk143_text_follows_a_track_kept_on_a_null_layer(self):
        """VK-143: a `null` layer carries the track (and draws nothing); a layer with `parent` moves with it and reports the same path in `--info`."""
        import json
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_u", _scenes([{"fx": "null", "id": "car", "track": {"file": "track.json", "name": "car"}}, {"fx": "FX-01", "picture": "VA-01", "parent": "car"}]))
            data = {"tracks": {"car": {"size": [100, 100], "samples": [[0.0, 10.0, 10.0], [1.0, 60.0, 10.0]], "lost": []}}}
            (root / "track.json").write_text(json.dumps(data), encoding="utf-8")
            _, early = _frame(root, 0.0)
            _, late = _frame(root, 0.8)
            moved = late["frames"][0]["layers"][1]["transform"][0] - early["frames"][0]["layers"][1]["transform"][0]
            self.assertGreater(moved, 100.0)
            self.assertIn("track car", late["frames"][0]["layers"][0]["detail"])


if __name__ == "__main__":
    unittest.main()
