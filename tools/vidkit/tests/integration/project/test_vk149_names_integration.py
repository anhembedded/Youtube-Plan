"""Integration: an effect written by name and a `comment` in a scene file, through the real `video-frame` (VK-149, VK-152)."""
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes


def layer(fx: str, **extra) -> dict:
    return {"fx": fx, "picture": "VA-01", "keys": [{"t": 0.0, "x": 0.0}, {"t": 0.9, "x": 100.0}], **extra}


class TestVk149NamesIntegration(unittest.TestCase):
    def info(self, scenes: dict) -> dict:
        with tempfile.TemporaryDirectory() as tmp:
            code, env = _frame(write_project(Path(tmp) / "VP-999_n", scenes), 0.5)
        self.assertEqual(code, 0, env)
        return env["frames"]

    def test_vk149_a_name_builds_the_same_frame_info_as_its_code(self):
        """VK-149: `"fx": "micro-push"` gives the same frame report as `"fx": "FX-01"`."""
        self.assertEqual(self.info(_scenes([layer("micro-push")])), self.info(_scenes([layer("FX-01")])))

    def test_vk152_a_comment_at_scene_and_layer_level_changes_nothing(self):
        """VK-152: `comment` on the scene and on a layer is read without a warning and the frame report is the one without it."""
        plain = self.info(_scenes([layer("FX-01")]))
        scenes = _scenes([layer("FX-01", comment="slow push on the map photo")])
        scenes["scenes"][0]["comment"] = "opening scene"
        self.assertEqual(self.info(scenes), plain)

