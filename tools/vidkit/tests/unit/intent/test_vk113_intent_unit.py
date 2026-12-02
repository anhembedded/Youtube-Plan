"""Unit tests for `vidkit.intent` (VK-113, D-196)."""
import unittest

from vidkit.core import VidkitError
from vidkit.intent import (
    IntentPack, IntentScene, PictureMeta, ShotIntent,
    SubjectFramingPolicy, DefaultIntentExpander, VideoRegistry,
)


class TestVk113IntentUnit(unittest.TestCase):
    def test_vk113_framing_policy_units_and_bounds(self):
        """VK-113: FramingPolicy computes `(cx, cy, w0, w1)` in source-image pixels."""
        pic = PictureMeta("VA-01", (1600, 900), (("hero", (200, 100, 600, 500)),))
        pack = IntentPack(
            "T",
            moves=(
                ("push", (("of", "subject"), ("from", 1.1), ("to", 0.95))),
                ("pull", (("of", "picture"), ("from", 0.9), ("to", 1.0))),
            ),
        )
        policy = SubjectFramingPolicy()
        self.assertEqual(policy.frame(pic, "push", "hero", pack), (400.0, 300.0, 440.0, 380.0))
        self.assertEqual(policy.frame(pic, "pull", None, pack), (800.0, 450.0, 1440.0, 1600.0))

    def test_vk113_intent_error_has_pointer_and_fix(self):
        """VK-113: missing subject or move raises `VidkitError` with non-empty `pointer` and `fix`."""
        pic = PictureMeta("VA-01", (1600, 900), ())
        pack = IntentPack("T", moves=(("push", (("of", "subject"), ("from", 1.1), ("to", 0.95))),))
        reg = VideoRegistry(pictures=(pic,))
        sc = IntentScene("SC-1", (ShotIntent("end", picture=(("id", "VA-01"), ("focus", "missing"), ("move", "push"))),))
        with self.assertRaises(VidkitError) as ctx:
            DefaultIntentExpander().expand(sc, pack, reg, file="scenes.json")
        self.assertIn("/scenes/SC-1/shots/0/picture", ctx.exception.pointer or "")
        self.assertTrue(ctx.exception.fix)
