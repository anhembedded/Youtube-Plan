import unittest

from vidkit.project.impl.scene_key_checker import _is_moment


class TestMomentEndAnchor(unittest.TestCase):
    def test_vk151_a_say_moment_may_carry_end_true_and_plus_but_end_must_be_a_bool(self):
        """VK-151: `{"say": "x", "end": true}` is a moment (with or without `plus`); `"end": "yes"` or a missing phrase is not."""
        self.assertTrue(_is_moment({"say": "x"}))
        self.assertTrue(_is_moment({"say": "x", "end": True}))
        self.assertTrue(_is_moment({"say": "x", "end": True, "plus": 0.2}))
        self.assertFalse(_is_moment({"say": "x", "end": "yes"}))
        self.assertFalse(_is_moment({"end": True}))
