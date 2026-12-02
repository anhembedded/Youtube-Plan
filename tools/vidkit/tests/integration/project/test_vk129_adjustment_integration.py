"""Integration: an `adjust` layer with a `pack.looks` name, through the real scene file and `video-frame --info --json` (VK-129)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes


class TestVk129AdjustmentIntegration(unittest.TestCase):
    def test_vk129_look_name_is_resolved_from_the_pack_and_listed_by_info(self):
        """VK-129: `look: dusk` becomes the pack's numbers and `--info` reports them in `detail`."""
        with tempfile.TemporaryDirectory() as tmp:
            scenes = _scenes([{"fx": "FX-01", "picture": "VA-01"}, {"fx": "adjust", "look": "dusk", "span": [0.0, 1.0]}])
            scenes["pack"] = {"looks": {"dusk": {"brightness": 0.7, "saturation": 0.8}}}
            root = write_project(Path(tmp) / "VP-999_a", scenes)
            code, env = _frame(root, 0.5)
            self.assertEqual(code, 0)
            layer = env["frames"][0]["layers"][1]
            self.assertEqual(layer["detail"], "adjust brightness=0.7 saturation=0.8")

    def test_vk129_unknown_look_names_the_known_ones_and_a_fix(self):
        """VK-129: an unknown look stops the read with the known names and a fix."""
        with tempfile.TemporaryDirectory() as tmp:
            scenes = _scenes([{"fx": "FX-01", "picture": "VA-01"}, {"fx": "adjust", "look": "dusc", "span": [0.0, 1.0]}])
            scenes["pack"] = {"looks": {"dusk": {"brightness": 0.7}}}
            root = write_project(Path(tmp) / "VP-999_b", scenes)
            code, env = _frame(root, 0.5)
            self.assertNotEqual(code, 0)
            text = json.dumps(env)
            self.assertIn("dusk", text)
            self.assertIn("use `dusk`", text)


if __name__ == "__main__":
    unittest.main()
