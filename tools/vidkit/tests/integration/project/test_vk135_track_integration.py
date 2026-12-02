"""Integration: `video-track` writes a path and a layer with `track` follows it, read through `--info` (VK-135)."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.project.impl.cli import main

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _frame, _scenes
from tests.module.media.test_vk135_tracker import cv2, write_clip


@unittest.skipIf(cv2 is None, "the `motion` extra (opencv-python-headless, numpy) is not installed")
class TestVk135TrackIntegration(unittest.TestCase):
    def test_vk135_track_file_then_layer_follows_it(self):
        """VK-135: `video-track` saves the path; a layer with `track` reports it in `--info`, and a second name keeps the first in the file."""
        with tempfile.TemporaryDirectory() as tmp:
            clip, out = Path(tmp) / "c.avi", Path(tmp) / "VP-999_t" / "track.json"
            write_clip(clip, 20)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(main(["video-track", str(clip), "--box", "70", "60", "130", "120", "--name", "car", "--out", str(out)]), 0)
                self.assertEqual(main(["video-track", str(clip), "--box", "70", "60", "130", "120", "--name", "car2", "--out", str(out)]), 0)
            self.assertEqual(sorted(json.loads(out.read_text(encoding="utf-8"))["tracks"]), ["car", "car2"])
            self.assertIn("never lost", buf.getvalue())
            root = write_project(out.parent, _scenes([{"fx": "FX-01", "picture": "VA-01", "track": {"file": "track.json", "name": "car"}}]))
            code, env = _frame(root, 0.5)
            self.assertEqual(code, 0)
            self.assertIn("track car", env["frames"][0]["layers"][0]["detail"])

    def test_vk135_missing_track_name_fails_with_a_fix(self):
        """VK-135: a layer naming a path that is not in the file fails with the command that makes it."""
        with tempfile.TemporaryDirectory() as tmp:
            root = write_project(Path(tmp) / "VP-999_t", _scenes([{"fx": "FX-01", "picture": "VA-01", "track": {"file": "track.json", "name": "car"}}]))
            (root / "track.json").write_text(json.dumps({"size": [320, 240], "tracks": {}}), encoding="utf-8")
            code, env = _frame(root, 0.5)
            self.assertNotEqual(code, 0)
            self.assertIn("video-track", json.dumps(env))


if __name__ == "__main__":
    unittest.main()
