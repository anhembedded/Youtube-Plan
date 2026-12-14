"""Integration: a layer follows another through the real scene file and `video-frame --info --json` (VK-128)."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.project.impl.cli import main

from ._vk_project_fixture import write_project

REPO = Path(__file__).resolve().parents[4].parent


def _frame(root: Path, at: float, extra: list[str] | None = None) -> tuple[int, dict]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = main(["video-frame", str(root), "--repo", str(REPO), "--at", str(at), "--info", "--no-image", "--json", *(extra or [])])
    env = json.loads(buf.getvalue())
    for frame in env.get("frames", []):      # the picture clip every timeline scene starts with and the source line are not the layers a test wrote
        frame["layers"] = [lay for k, lay in enumerate(frame["layers"]) if k and lay["kind"] != "source_line"]
    return code, env


def _scenes(layers: list[dict]) -> dict:
    return {"scenes": [{"name": "SC-1", "source": "Test", "layers": layers}]}


MOVING = {"fx": "FX-01", "id": "photo", "picture": "VA-01", "keys": [{"t": 0.0, "x": 0.0, "y": 0.0}, {"t": 0.9, "x": 100.0, "y": 0.0}]}


class TestVk128ParentingIntegration(unittest.TestCase):
    def test_vk128_child_box_moves_with_its_parent(self):
        """VK-128: a label that follows the photo moves by the photo's displacement at every frame."""
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_p", _scenes([MOVING, {"fx": "FX-01", "picture": "VA-01", "parent": "photo", "parent_offset": [0, 0]}]))
            _, early = _frame(root, 0.0)
            _, late = _frame(root, 0.8)
            parent_dx = late["frames"][0]["layers"][0]["transform"][0] - early["frames"][0]["layers"][0]["transform"][0]
            child = late["frames"][0]["layers"][1]
            self.assertGreater(abs(parent_dx), 50.0)
            self.assertAlmostEqual(parent_dx, child["transform"][0] - early["frames"][0]["layers"][1]["transform"][0], places=1)
            self.assertEqual(child["follows"], "photo")

    def test_vk128_null_layer_is_a_handle_that_moves_children(self):
        """VK-128: a `null` layer draws nothing and moves the layer that follows it."""
        with tempfile.TemporaryDirectory() as tmp:
            null = {"fx": "null", "id": "rig", "keys": [{"t": 0.0, "x": 0.0, "y": 0.0}, {"t": 0.9, "x": 0.0, "y": 80.0}]}
            root = write_project(Path(tmp) / "VP-999_n", _scenes([null, {"fx": "FX-01", "picture": "VA-01", "parent": "rig"}]))
            _, early = _frame(root, 0.0)
            _, late = _frame(root, 0.8)
            child = lambda env: env["frames"][0]["layers"][1]["transform"][1]
            self.assertGreater(child(late) - child(early), 40.0)

    def test_vk128_follow_to_a_missing_parent_fails_with_pointer_and_fix(self):
        """VK-128: `parent` that names no earlier layer stops the build with a pointer and a fix."""
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_e", _scenes([{"fx": "FX-01", "picture": "VA-01", "parent": "ghost"}]))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = main(["video-frame", str(root), "--repo", str(REPO), "--at", "0.2", "--info", "--no-image", "--json"])
            self.assertNotEqual(code, 0)
            self.assertIn("ghost", buf.getvalue())
            self.assertIn("id: ghost", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
