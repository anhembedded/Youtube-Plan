import tempfile
import unittest
from pathlib import Path

from tests.module.project.test_video_builder import builder, make_project, scenes_file
from vidkit.core import VidkitError


def camera(keys):
    data = scenes_file()
    data["scenes"][0]["cameras"] = {"main": {"picture": "VA-01", "keys": keys}}
    data["scenes"][0]["layers"] = [{"fx": "FX-02", "camera": "main", "picture": "VA-01"}]
    return data


class TestCameraKeyOrder(unittest.TestCase):
    def test_regression_camera_keys_that_come_out_of_time_order_are_an_error_not_a_back_and_forth(self):
        """Video 06, 2026-11-13 (VK-48, VK-62; owner: at 1:24 to 1:25 the picture moves for no reason): the keys for "bao quan" and "anh lac" were written in that order but the
        voice says the second words only half a second after the first, so once the cues were resolved the second key (minus 0.6 s) fell before the first (plus 0.2 s); the kit
        sorted them silently and the camera went to the crown, down to the necklace and up to the crown again; keys out of time order are now an error that names the scene
        and the keys, and keys in order build as before."""
        late = [{"t": 0, "x": 32, "y": 32, "w": 40}, {"t": {"say": "four", "plus": 0.2}, "x": 32, "y": 20, "w": 30}, {"t": {"say": "three", "plus": 0.5}, "x": 32, "y": 40, "w": 30}]
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(VidkitError) as cm:
            builder().build(make_project(Path(tmp), camera(late)))
        self.assertEqual(cm.exception.scene, "SC-1")
        self.assertIn("not in time order", str(cm.exception))
        self.assertIn("fix:", str(cm.exception))
        ordered = [late[0], late[2], late[1]]
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(builder().build(make_project(Path(tmp), camera(ordered))).scene.scene_names, ("SC-1", "SC-2"))


if __name__ == "__main__":
    unittest.main()
