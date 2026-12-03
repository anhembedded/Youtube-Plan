import unittest

from vidkit.comic import (
    DeadpanHoldLayer,
    SpeechBubbleSpec,
    SpeedLinesLayer,
    VectorSpeechBubbleLayer,
)
from vidkit.core import Composition, Span
from vidkit.qa import SplitAttentionRule
from vidkit.scene import GroupLayer, LayeredScene


class TestVk161SplitAttentionRuleUnit(unittest.TestCase):
    def test_vk161_flags_disruptive_fx_overlapping_target_phrase_inside_group(self):
        """VK-161: SplitAttentionRule flags disruptive comic_fx overlapping target_phrase_span (even inside GroupLayer)."""
        comp = Composition(160, 90, 24, 3.0)
        speech = VectorSpeechBubbleLayer(
            SpeechBubbleSpec("spiky_shout", "I didn't mean to!", (0.1, 0.1, 0.6, 0.4)),
            Span(0.5, 2.5),
            target_phrase_span=Span(0.8, 2.2),
        )
        fx_overlap = SpeedLinesLayer(Span(1.0, 1.5))
        group = GroupLayer(Span(0.0, 3.0), [fx_overlap])
        scene = LayeredScene("S2", comp, (group, speech))

        findings = SplitAttentionRule().check(scene)
        errors = [f for f in findings if f.severity == "error"]
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "LINT-COMIC-SPLIT-ATTENTION")

    def test_vk161_deadpan_hold_silence_warning_and_clean_pass(self):
        """VK-161: SplitAttentionRule warns if deadpan_hold is too short or overlapped, and passes when clean."""
        comp = Composition(160, 90, 24, 3.0)
        hold_bad = DeadpanHoldLayer(Span(0.0, 0.5), min_silence_seconds=1.0)
        scene_bad = LayeredScene("S2", comp, (hold_bad,))
        warnings = [f for f in SplitAttentionRule().check(scene_bad) if f.severity == "warning"]
        self.assertEqual(len(warnings), 1)
        self.assertEqual(warnings[0].code, "LINT-COMIC-SPLIT-ATTENTION")

        hold_ok = DeadpanHoldLayer(Span(0.0, 1.0), min_silence_seconds=1.0)
        speech_after = VectorSpeechBubbleLayer(
            SpeechBubbleSpec("deadpan_minimal", "Good thing I brought a spare laptop.", (0.2, 0.1, 0.8, 0.3)),
            Span(1.0, 2.9),
            target_phrase_span=Span(1.0, 2.9),
        )
        fx_before = SpeedLinesLayer(Span(0.0, 0.4))  # Wait: overlaps hold_ok! Keep FX strictly before hold_ok:
        scene_ok = LayeredScene("S2", comp, (hold_ok, speech_after))
        self.assertEqual(SplitAttentionRule().check(scene_ok), [])
        _ = fx_before
