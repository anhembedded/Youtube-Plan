"""Unit tests for FX-15 RulerTimeline (VK-71)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import VidkitError
from vidkit.fx import RulerTimeline


class TestRulerTimelineUnit(unittest.TestCase):
    def test_vk_71_ruler_timeline_validation(self):
        """VK-71: end_year <= start_year raises VidkitError."""
        with self.assertRaises(VidkitError) as cm:
            RulerTimeline((0.0, 3.0), 1800, 1700)
        self.assertIn("end_year", str(cm.exception))
        self.assertTrue(cm.exception.fix)

    def test_vk_71_ruler_timeline_properties(self):
        """VK-71: span, kind, source, text, amount, and bounds behave as expected."""
        events = [
            {"year": 1698, "label": "KHOẢNG 1698", "note": "niên đại cuộn ba", "level": 0},
            (1979, "1979", "Met mua cuộn ba", 0, "r"),
        ]
        dims = [{"start": 1689, "end": 1751, "label": "62 năm"}]
        sils = [(1698, 1979, "hồ sơ không nói")]
        ruler = RulerTimeline(
            (1.0, 5.0), 1680, 1780,
            title="Cuộn ba", fig="FIG. 3", subtitle="Thuyết minh",
            footer="Metropolitan", events=events, dimensions=dims,
            silences=sils, scale_break={"after": 1780, "resume": 1970},
            edge=0.5
        )
        from vidkit.core import Span
        self.assertEqual(ruler.span, Span(1.0, 5.0))
        self.assertEqual(ruler.kind, "text")
        self.assertEqual(ruler.source, "")
        text = ruler.text
        self.assertIn("FIG. 3", text)
        self.assertIn("Cuộn ba", text)
        self.assertIn("KHOẢNG 1698 niên đại cuộn ba", text)
        self.assertIn("1979 Met mua cuộn ba", text)
        self.assertIn("62 năm", text)
        self.assertIn("hồ sơ không nói", text)

        # Amount and bounds
        ctx = make_ctx()
        self.assertEqual(ruler.amount(0.5), 0.0)
        self.assertIsNone(ruler.bounds(0.5, ctx, (1920, 1080)))
        self.assertAlmostEqual(ruler.amount(3.0), 1.0)
        self.assertIsNotNone(ruler.bounds(3.0, ctx, (1920, 1080)))
