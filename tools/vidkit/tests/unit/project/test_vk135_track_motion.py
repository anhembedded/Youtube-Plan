"""VK-135: a layer follows a tracked path; a lost path holds the last place and says so; building never imports OpenCV."""
import ast
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import Span, VidkitError
from vidkit.project.impl.track_motion import TrackMotion, track_motion

SAMPLES = ((0.0, 10.0, 5.0), (1.0, 20.0, 5.0), (2.0, 20.0, 25.0))


class _Scope:
    def __init__(self, folder):
        self.folder, self.size = folder, (200, 100)


class TestVk135TrackMotion(unittest.TestCase):
    def test_vk135_offset_is_the_distance_moved_scaled_to_the_frame(self):
        """VK-135: the layer starts where it is and moves by the region's travel times the scale; at the start the offset is 0."""
        m = TrackMotion("car", SAMPLES, (), 2.0, 0.0)
        self.assertEqual(m.sample(0.0, Span(0, 3))[:2], (0.0, 0.0))
        self.assertEqual(m.sample(0.5, Span(0, 3))[:2], (10.0, 0.0))
        self.assertEqual(m.sample(2.0, Span(0, 3))[:2], (20.0, 40.0))

    def test_vk135_after_the_path_ends_the_layer_holds_and_is_flagged_lost(self):
        """VK-135: past the last sample the layer holds its place; `--info` says LOST from the first lost second."""
        m = TrackMotion("car", SAMPLES, (2.0,), 1.0, 0.0)
        self.assertEqual(m.sample(5.0, Span(0, 9))[:2], m.sample(2.0, Span(0, 9))[:2])
        self.assertNotIn("LOST", m.detail_at(1.0))
        self.assertIn("LOST", m.detail_at(2.5))

    def test_vk135_origin_shifts_the_start_second(self):
        """VK-135: `from` 1 makes the scene start at clip second 1, where the offset is 0."""
        m = TrackMotion("car", SAMPLES, (), 1.0, 1.0)
        self.assertEqual(m.sample(0.0, Span(0, 3))[:2], (0.0, 0.0))
        self.assertEqual(m.sample(1.0, Span(0, 3))[:2], (0.0, 20.0))

    def test_vk135_missing_file_or_name_names_the_fix(self):
        """VK-135: a missing file, a missing name and a bad `from` each raise an error with pointer and fix."""
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "t.json").write_text(json.dumps({"size": [100, 50], "tracks": {"car": {"samples": [[0, 1, 1]]}}}), encoding="utf-8")
            for cfg in ("x", {"file": "nope.json", "name": "car"}, {"file": "t.json", "name": "bus"}, {"file": "t.json", "name": "car", "from": "a"}):
                with self.assertRaises(VidkitError) as c:
                    track_motion(cfg, _Scope(Path(tmp)), "/scenes/0/layers/0/track")
                self.assertTrue(c.exception.fix and c.exception.pointer)
            self.assertIsInstance(track_motion({"file": "t.json", "name": "car"}, _Scope(Path(tmp)), "/p"), TrackMotion)

    def test_vk135_building_does_not_import_opencv(self):
        """VK-135: the module that reads a track file imports neither cv2 nor numpy, so a build works without the `motion` extra."""
        src = (Path(__file__).parents[3] / "vidkit" / "project" / "impl" / "track_motion.py").read_text(encoding="utf-8")
        names = {n.names[0].name.split(".")[0] for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Import)} | {n.module.split(".")[0] for n in ast.walk(ast.parse(src)) if isinstance(n, ast.ImportFrom) and n.module}
        self.assertFalse(names & {"cv2", "numpy"})


if __name__ == "__main__":
    unittest.main()
