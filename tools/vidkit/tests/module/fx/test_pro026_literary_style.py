"""Module and unit tests for PRO-026 literary typography style on FX-22 and FX-29."""
from __future__ import annotations

import sys
import unittest
from unittest import mock

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme, VidkitError
from vidkit.fx import EditorialTitle, ObjectCaption
from vidkit.fx.impl.literary_style import corner_scrim_patch


class TestPro026LiteraryStyle(unittest.TestCase):
    def _ctx(self):
        th = Theme(accent=(197, 160, 89), text=(240, 236, 226))
        return make_ctx(theme=th)

    def test_fx22_literary_renders_left_half_without_hard_black_border(self) -> None:
        """PRO-026: FX-22 literary sits in the left half with soft corner scrim and no hard sticker border."""
        ctx = self._ctx()
        canvas = PillowCanvas((1920, 1080), (140, 140, 140))
        cap = ObjectCaption(
            "PHỐ ĐÈN ĐỎ",
            (0.0, 6.0),
            lines=["“Tên thật nằm trong sổ nợ.”"],
            at=(0.052, 0.72),
            style="literary",
        )
        cap.draw(canvas, 3.0, ctx)
        # Bottom-left corner is darkened smoothly relative to top-right
        bl = canvas.image.getpixel((40, 1040))
        tr = canvas.image.getpixel((1880, 40))
        self.assertLess(bl[0], tr[0] - 40, f"expected soft bottom-left darkening, got bl={bl} tr={tr}")
        self.assertEqual(tr[:3], (140, 140, 140))
        # Ink bounds stay cleanly inside the frame and left half
        rect = cap.bounds(3.0, ctx, (1920, 1080))
        self.assertIsNotNone(rect)
        self.assertLess(rect.x1, 1920 * 0.55)
        self.assertLessEqual(rect.y1, 1080)

    def test_fx22_literary_validates_options(self) -> None:
        """PRO-026: invalid style, rule_opacity, or scrim raises VidkitError."""
        with self.assertRaises(VidkitError):
            ObjectCaption("A", (0.0, 4.0), style="comic")
        with self.assertRaises(VidkitError):
            ObjectCaption("A", (0.0, 4.0), style="literary", rule_opacity=1.5)
        with self.assertRaises(VidkitError):
            ObjectCaption("A", (0.0, 4.0), style="literary", scrim=-0.1)

    def test_fx22_literary_drift_settles_at_end_of_fade_in(self) -> None:
        """PRO-026: FX-22 literary text rises gently during fade-in without crashing and is identical across static_spans."""
        ctx = self._ctx()
        cap = ObjectCaption("ÁO TRẮNG", (0.0, 6.0), lines=["“Câu hỏi mẹ không trả lời.”"], style="literary", edge=0.85, drift_px=6.0)
        mid_fade = PillowCanvas((640, 360), (20, 20, 20))
        cap.draw(mid_fade, 0.25, ctx)
        c1, c2 = PillowCanvas((640, 360), (20, 20, 20)), PillowCanvas((640, 360), (20, 20, 20))
        cap.draw(c1, 2.0, ctx)
        cap.draw(c2, 4.0, ctx)
        self.assertNotEqual(mid_fade.image.tobytes(), c1.image.tobytes())
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())
        cap.clear_cache()
        c3 = PillowCanvas((640, 360), (20, 20, 20))
        cap.draw(c3, 2.0, ctx)
        self.assertEqual(c1.image.tobytes(), c3.image.tobytes())

    def test_fx29_literary_title_has_no_letterbox_rules_or_grey_oval(self) -> None:
        """PRO-026: FX-29 literary title draws clean black background with zero top/bottom horizontal lines and zero center oval."""
        ctx = self._ctx()
        canvas = PillowCanvas((1920, 1080), (5, 5, 5))
        card = EditorialTitle(
            "LÀM ĐĨ",
            (0.0, 4.0),
            subtitle="Vũ Trọng Phụng",
            size=58,
            style="literary",
            mode="title",
        )
        card.draw(canvas, 2.0, ctx)
        # Check where default letterbox rules used to be (y = round(1080*0.091) = 98, and 1080-98 = 982)
        for y in (97, 98, 99, 981, 982, 983):
            px = canvas.image.getpixel((100, y))[:3]
            self.assertEqual(px, (5, 5, 5), f"unexpected rule pixel at y={y}: {px}")
        # Check far left/right of middle band has zero grey oval banding
        self.assertEqual(canvas.image.getpixel((200, 540))[:3], (5, 5, 5))
        self.assertEqual(canvas.image.getpixel((1720, 540))[:3], (5, 5, 5))
        # Center title region has warm ivory ink
        mid_pixels = [canvas.image.getpixel((x, 520))[:3] for x in range(860, 1060, 2)]
        self.assertTrue(any(p[0] > 180 for p in mid_pixels), "expected bright serif title ink in center")

    def test_fx29_literary_quote_has_no_rule_and_renders_centered_ink(self) -> None:
        """PRO-026: FX-29 literary quote renders centered italic serif text without horizontal rules or grey scrim."""
        ctx = self._ctx()
        canvas = PillowCanvas((1920, 1080), (5, 5, 5))
        card = EditorialTitle(
            "“Đừng kết tội em khi chưa đọc hết.”",
            (0.0, 5.0),
            size=34,
            style="literary",
            mode="quote",
        )
        card.draw(canvas, 2.5, ctx)
        self.assertEqual(canvas.image.getpixel((100, 98))[:3], (5, 5, 5))
        self.assertEqual(canvas.image.getpixel((200, 540))[:3], (5, 5, 5))
        mid_pixels = [canvas.image.getpixel((x, 540))[:3] for x in range(700, 1220, 2)]
        self.assertTrue(any(p[0] > 180 for p in mid_pixels), "expected quote ink in center")

    def test_fx29_literary_validates_options(self) -> None:
        """PRO-026: invalid style, mode, or rule_opacity raises VidkitError."""
        with self.assertRaises(VidkitError):
            EditorialTitle("T", (0.0, 4.0), style="bad")
        with self.assertRaises(VidkitError):
            EditorialTitle("T", (0.0, 4.0), style="literary", mode="banner")
        with self.assertRaises(VidkitError):
            EditorialTitle("T", (0.0, 4.0), style="literary", rule_opacity=2.0)

    def test_corner_scrim_pillow_fallback(self) -> None:
        """PRO-026: corner scrim patch works cleanly without numpy."""
        with mock.patch.dict(sys.modules, {"numpy": None}):
            p = corner_scrim_patch((200, 120), strength=0.7)
        self.assertEqual(p.size, (200, 120))
        self.assertGreater(p.getpixel((16, 108))[3], 120)
        self.assertEqual(p.getpixel((199, 0))[3], 0)
