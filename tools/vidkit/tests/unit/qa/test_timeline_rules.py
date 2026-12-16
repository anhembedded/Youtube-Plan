"""VK-178: the six BP-08 timeline rules, each on a hand-made `TimelineView`."""
from __future__ import annotations

import unittest

from vidkit.qa import (BedRangeRule, BedShot, CameraMixRule, DoubleCropRule, JoinMixRule, JoinUse, OriginDwellRule, OverlayMotionRule, OverlayShot, PictureShot, RuleSetTimelineRules, TimelineView)


def shot(clip: str, start: float, end: float, origin: str | None = "VA-01", zoom: tuple | None = None, loss: float | None = None) -> PictureShot:
    return PictureShot(clip, start, end, "PL-1", origin, loss, zoom[0] if zoom else None, zoom[1] if zoom else None, f"/tracks/0/clips/{clip}")


def view(pictures=(), overlays=(), joins=(), beds=(), portrait=True) -> TimelineView:
    return TimelineView("t.json", portrait, tuple(pictures), tuple(overlays), tuple(joins), tuple(beds))


class TestDwell(unittest.TestCase):
    """VK-178 (Dwell)."""

    def rule(self, **kw):
        return OriginDwellRule(kw.get("seconds", 7.0), kw.get("portrait_only", True), kw.get("severity", "warning"))

    def test_vk178_at_the_limit_passes_and_over_it_is_a_finding(self):
        self.assertEqual(self.rule().check(view([shot("A", 0, 7.0)])), [])
        found = self.rule().check(view([shot("A", 0, 7.2)]))
        self.assertEqual([f.code for f in found], ["LINT-DWELL"])
        self.assertEqual((found[0].severity, found[0].pointer, found[0].second), ("warning", "t.json#/tracks/0/clips/A", 0))

    def test_vk178_touching_clips_of_one_picture_add_up_and_a_gap_breaks_the_run(self):
        touching = view([shot("A", 0, 4.0), shot("B", 4.0, 8.0)])
        self.assertEqual(len(self.rule().check(touching)), 1)
        gap = view([shot("A", 0, 4.0), shot("B", 4.5, 8.5)])
        self.assertEqual(self.rule().check(gap), [])

    def test_vk178_another_picture_breaks_the_run(self):
        self.assertEqual(self.rule().check(view([shot("A", 0, 4.0), shot("B", 4.0, 5.0, "VA-02"), shot("C", 5.0, 9.0)])), [])

    def test_vk178_live_footage_and_unknown_origin_never_count(self):
        self.assertEqual(self.rule().check(view([shot("A", 0, 20.0, "VF-06")])), [])
        self.assertEqual(self.rule().check(view([shot("A", 0, 20.0, None)])), [])

    def test_vk178_a_landscape_frame_is_not_checked_unless_asked(self):
        long = view([shot("A", 0, 20.0)], portrait=False)
        self.assertEqual(self.rule().check(long), [])
        self.assertEqual(len(self.rule(portrait_only=False).check(long)), 1)

    def test_vk178_the_severity_is_the_one_given(self):
        self.assertEqual(self.rule(severity="error").check(view([shot("A", 0, 9.0)]))[0].severity, "error")


class TestDoubleCrop(unittest.TestCase):
    """VK-178 (DoubleCrop)."""

    rule = DoubleCropRule(0.10, 1.05, 1.12, "error")

    def test_vk178_deep_zoom_on_a_cut_picture_takes_the_build_severity(self):
        found = self.rule.check(view([shot("A", 0, 3, zoom=(1.0, 1.3), loss=0.4)]))
        self.assertEqual([(f.code, f.severity) for f in found], [("LINT-DOUBLE-CROP", "error")])

    def test_vk178_between_warn_and_error_is_always_a_warning(self):
        found = self.rule.check(view([shot("A", 0, 3, zoom=(1.0, 1.08), loss=0.4)]))
        self.assertEqual([f.severity for f in found], ["warning"])

    def test_vk178_little_cut_or_little_zoom_or_no_camera_passes(self):
        self.assertEqual(self.rule.check(view([shot("A", 0, 3, zoom=(1.0, 1.3), loss=0.05)])), [])
        self.assertEqual(self.rule.check(view([shot("A", 0, 3, zoom=(1.0, 1.01), loss=0.4)])), [])
        self.assertEqual(self.rule.check(view([shot("A", 0, 3)])), [])


class TestTextMotion(unittest.TestCase):
    """VK-178 (TextMotion)."""

    def overlay(self, dz, transparent):
        return OverlayShot("hdr", 0.0, 3.0, "PL-513", dz, transparent, "/tracks/1/clips/0")

    def test_vk178_a_still_transparent_overlay_passes(self):
        self.assertEqual(OverlayMotionRule("warning").check(view(overlays=[self.overlay(0.0, True)])), [])

    def test_vk178_a_zooming_or_opaque_overlay_is_a_finding(self):
        rule = OverlayMotionRule("warning")
        self.assertIn("zooms", rule.check(view(overlays=[self.overlay(0.03, True)]))[0].message)
        self.assertIn("not transparent", rule.check(view(overlays=[self.overlay(0.0, False)]))[0].message)


class TestCameraMix(unittest.TestCase):
    """VK-178 (CameraMix)."""

    def clips(self, zooming, still):
        return [shot(str(k), k, k + 1, zoom=(1.0, 1.2)) for k in range(zooming)] + [shot(f"s{k}", 50 + k, 51 + k, zoom=(1.0, 1.0)) for k in range(still)]

    def test_vk178_more_than_the_share_zooming_in_is_one_finding(self):
        found = CameraMixRule(0.45, "warning").check(view(self.clips(5, 4)))
        self.assertEqual([f.code for f in found], ["LINT-CAMERA-MIX"])

    def test_vk178_at_the_share_or_with_few_clips_passes(self):
        self.assertEqual(CameraMixRule(0.5, "warning").check(view(self.clips(5, 5))), [])
        self.assertEqual(CameraMixRule(0.45, "warning").check(view(self.clips(4, 0))), [])

    def test_vk178_footage_clips_are_not_counted(self):
        self.assertEqual(CameraMixRule(0.45, "warning").check(view(self.clips(0, 3) + [shot(f"f{k}", 90 + k, 91 + k) for k in range(9)])), [])


class TestJoinMix(unittest.TestCase):
    """VK-178 (JoinMix)."""

    def joins(self, *fx):
        return [JoinUse(f"c{k}", f, 0.35, f"/tracks/0/clips/{k}") for k, f in enumerate(fx)]

    def test_vk178_three_named_joins_of_one_effect_is_a_finding(self):
        self.assertEqual([f.code for f in JoinMixRule("warning").check(view(joins=self.joins("FX-11", "FX-11", "FX-11")))], ["LINT-JOIN-MIX"])

    def test_vk178_a_mix_or_fewer_than_three_passes(self):
        self.assertEqual(JoinMixRule("warning").check(view(joins=self.joins("FX-11", "FX-11", "FX-12"))), [])
        self.assertEqual(JoinMixRule("warning").check(view(joins=self.joins("FX-11", "FX-11"))), [])
        self.assertEqual(JoinMixRule("warning").check(view()), [])


class TestBedRange(unittest.TestCase):
    """VK-178 (BedRange)."""

    def test_vk178_outside_the_advised_range_is_a_finding_and_unwritten_is_not(self):
        beds = [BedShot("a", 0, 5, 9.0, "/p/a"), BedShot("b", 5, 9, 15.5, "/p/b"), BedShot("c", 9, 12, None, "/p/c"), BedShot("d", 12, 15, 4.0, "/p/d")]
        found = BedRangeRule(8.0, 15.0, "warning").check(view(beds=beds))
        self.assertEqual([f.pointer for f in found], ["t.json#/p/b", "t.json#/p/d"])


class TestBoundaries(unittest.TestCase):
    """VK-178: a limit written in the pack is allowed, one step past it is not."""

    def test_vk178_double_crop_edges(self):
        rule = DoubleCropRule(0.10, 1.05, 1.12, "error")
        at = lambda zoom, loss: rule.check(view([shot("A", 0, 3, zoom=(1.0, zoom), loss=loss)]))
        self.assertEqual(len(at(1.05, 0.2)), 1)            # the warn zoom itself is reported
        self.assertEqual(at(1.049, 0.2), [])
        self.assertEqual(at(1.05, 0.2)[0].severity, "warning")
        self.assertEqual(at(1.12, 0.2)[0].severity, "error")      # the error zoom itself takes the build level
        self.assertEqual(at(1.5, 0.10), [])                # a loss equal to the minimum is allowed

    def test_vk178_bed_range_edges(self):
        rule = BedRangeRule(8.0, 15.0, "warning")
        beds = [BedShot("lo", 0, 1, 8.0, "/a"), BedShot("hi", 1, 2, 15.0, "/b")]
        self.assertEqual(rule.check(view(beds=beds)), [])
        self.assertEqual(len(rule.check(view(beds=[BedShot("x", 0, 1, 15.01, "/c")]))), 1)

    def test_vk178_the_least_number_of_clips_is_a_parameter(self):
        zooming = [shot(str(k), k, k + 1, zoom=(1.0, 1.2)) for k in range(3)]
        self.assertEqual(CameraMixRule(0.45, "warning").check(view(zooming)), [])
        self.assertEqual(len(CameraMixRule(0.45, "warning", few=3).check(view(zooming))), 1)
        joins = [JoinUse(f"c{k}", "FX-11", 0.3, "/p") for k in range(2)]
        self.assertEqual(len(JoinMixRule("warning", few=2).check(view(joins=joins))), 1)


class TestRuleSet(unittest.TestCase):
    """VK-178 (RuleSet)."""

    def test_vk178_findings_of_all_rules_are_joined_in_order(self):
        rules = RuleSetTimelineRules((BedRangeRule(8.0, 15.0, "warning"), OverlayMotionRule("warning")))
        v = view(beds=[BedShot("b", 0, 5, 20.0, "/p/b")], overlays=[OverlayShot("o", 0, 1, "PL", 0.5, True, "/p/o")])
        self.assertEqual([f.code for f in rules.run(v)], ["LINT-BED-DB", "LINT-TEXT-MOTION"])


if __name__ == "__main__":
    unittest.main()
