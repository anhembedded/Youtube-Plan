import unittest

from vidkit.core import Composition, VidkitError


class TestComposition(unittest.TestCase):
    def test_unusable_compositions_are_refused_with_a_fix(self):
        for args in ((0, 1920, 30, 2.0), (1081, 1920, 30, 2.0), (1080, 1920, 0, 2.0), (1080, 1920, 30, 0.0), (1080, 1920, 30, 0.01)):
            with self.assertRaises(VidkitError) as cm:
                Composition(*args)
            self.assertIn("fix:", str(cm.exception))

    def test_composition_frame_count_and_time(self):
        """VK-03: two seconds at 30 fps are 60 frames and frame 45 is at 1.5 s."""
        c = Composition(1080, 1920, 30, 2.0)
        self.assertEqual((c.frames, c.time_of(45)), (60, 1.5))


class TestError(unittest.TestCase):
    def test_vidkit_error_carries_context(self):
        """VK-42: file, scene, second and the fix are in the message."""
        e = VidkitError("bad", file="a.png", scene="SC-2", second=1.25, fix="do x")
        for part in ("a.png", "SC-2", "1.25", "do x"):
            self.assertIn(part, str(e))
