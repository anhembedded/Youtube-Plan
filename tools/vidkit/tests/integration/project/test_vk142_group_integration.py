"""Integration (needs ffmpeg): a `group` through the scene file, `--info` and `video-scene --alpha` (VK-142, D-200)."""
import contextlib
import json
import io
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.project.impl.cli import main

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes

REPO = Path(__file__).resolve().parents[4].parent


class TestVk142GroupIntegration(unittest.TestCase):
    def test_vk142_group_is_listed_by_info(self):
        """VK-142: `--info` lists the group with its layer count."""
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_g", _scenes([{"fx": "FX-01", "picture": "VA-01"}, {"fx": "group", "layers": [{"fx": "FX-01", "picture": "VA-01"}, {"fx": "adjust", "brightness": 0.5}]}]))
            code, env = _frame(root, 0.5)
            self.assertEqual(code, 0)
            self.assertEqual(env["frames"][0]["layers"][1]["detail"], "group of 2 layers")

    def test_vk142_adjust_with_keys_outside_a_group_says_to_use_a_group(self):
        """VK-142: the error for an `adjust` that has `enter` names the group as the fix."""
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_h", _scenes([{"fx": "FX-01", "picture": "VA-01"}, {"fx": "adjust", "brightness": 0.5, "enter": "fade"}]))
            code, env = _frame(root, 0.5)
            self.assertNotEqual(code, 0)
            self.assertIn("group", str(env))

    def test_vk142_a_group_with_an_adjust_exports_a_clear_background(self):
        """VK-142: `--alpha png` of a scene whose only layer is a group with an adjust keeps the corner fully transparent (before, the adjust turned it black)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_i", {"scenes": [{"name": "SC-1", "source": "Test", "base": False, "layers": [{"fx": "group", "layers": [{"fx": "adjust", "brightness": 0.5}]}]}]})
            out = Path(tmp) / "out"
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                code = main(["video-scene", str(root), "SC-1", "--repo", str(REPO), "--draft-scale", "0.25", "--out", str(out), "--alpha", "png"])
            self.assertEqual(code, 0, buf.getvalue())
            frame = sorted(next(p for p in out.iterdir() if p.is_dir()).glob("*.png"))[0]
            self.assertEqual(Image.open(frame).getpixel((2, 2))[3], 0)

    def test_vk142_group_errors_carry_a_pointer_and_a_fix(self):
        """VK-142: a typo key in a child, and a group inside a group, are errors that name where and how to fix."""
        for child, word in (({"fx": "FX-01", "picure": "VA-01"}, "picture"), ({"fx": "group", "layers": []}, "inside a group")):
            with self.subTest(word), tempfile.TemporaryDirectory() as tmp:
                root = write_project(Path(tmp) / "VP-999_j", _scenes([{"fx": "group", "layers": [child]}]))
                code, env = _frame(root, 0.5)
                self.assertNotEqual(code, 0)
                text = json.dumps(env)
                self.assertIn("group/layers/0", text)
                self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
