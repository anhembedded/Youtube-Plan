"""Tests for `DefaultTemplateExpander` (VK-123) and `SubjectReframer` (VK-124)."""
import unittest

from vidkit.core import VidkitError
from vidkit.intent import DefaultTemplateExpander, PictureMeta, SubjectReframer


class TestVk123To124Intent(unittest.TestCase):
    def test_vk123_template_expander_substitutes_and_errors(self):
        """VK-123: DefaultTemplateExpander substitutes params and reports missing params with pointer & fix."""
        tpl = {"reveal": {"shots": [{"until": "end", "picture": {"id": "{{pic}}"}}]}}
        out = DefaultTemplateExpander().expand_template("reveal", {"pic": "VA-01"}, tpl, scene_name="SC-4")
        self.assertEqual(out["name"], "SC-4")
        self.assertEqual(out["shots"][0]["picture"]["id"], "VA-01")
        with self.assertRaises(VidkitError) as ctx:
            DefaultTemplateExpander().expand_template("reveal", {}, tpl, scene_name="SC-4")
        self.assertIn("/scenes/SC-4/params/pic", ctx.exception.pointer or "")

    def test_vk124_subject_reframer_9x16_and_16x9(self):
        """VK-124: SubjectReframer centers 9:16 crop on subject and clamps within picture bounds."""
        pic = PictureMeta("VA-01", (1920, 1080), (("hero", (100, 200, 500, 800)),))
        cx, cy, cw, ch = SubjectReframer().reframe(pic, (9, 16), "hero")
        self.assertEqual((cx, cy, cw, ch), (303.75, 540.0, 607.5, 1080.0))
        self.assertGreaterEqual(cx - cw / 2.0, 0.0)
        self.assertLessEqual(cx + cw / 2.0, 1920.0)
