"""Integration: `write_on` on an FX-24 mark through the real scene file and `video-frame --info` (VK-131)."""
import json
import tempfile
import unittest
from pathlib import Path

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes


def _mark(**extra) -> dict:
    return {"fx": "FX-24", "marks": [{"box": [0.2, 0.4, 0.7, 0.5], "start": 0.0, "kind": "underline", **extra}]}


class TestVk131TrimIntegration(unittest.TestCase):
    def _detail(self, layer: dict, at: float) -> str | None:
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_t", _scenes([layer]))
            code, env = _frame(root, at)
            self.assertEqual(code, 0)
            return env["frames"][0]["layers"][0].get("detail")

    def test_vk131_info_reports_path_length_and_drawn_share_over_time(self):
        """VK-131: `--info` shows the drawn share growing with `write_on`."""
        early = self._detail(_mark(write_on=0.8, ease="linear"), 0.2)
        late = self._detail(_mark(write_on=0.8, ease="linear"), 0.9)
        self.assertIn("underline path=", early)
        self.assertIn("drawn=0.00-0.25", early)
        self.assertIn("drawn=0.00-1.00", late)

    def test_vk131_a_mark_without_trim_reports_nothing_extra(self):
        """VK-131: with no `trim` or `write_on` the layer is unchanged and adds no detail."""
        self.assertIsNone(self._detail(_mark(), 0.5))

    def test_vk131_bad_trim_fails_with_a_fix(self):
        """VK-131: a trim past 1 stops the build, with the file, the scene and the fix."""
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_t", _scenes([_mark(trim=[0.0, 1.5])]))
            code, env = _frame(root, 0.5)
            self.assertNotEqual(code, 0)
            self.assertIn("trim: [start, end]", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
