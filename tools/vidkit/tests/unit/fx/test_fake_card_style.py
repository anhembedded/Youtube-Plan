import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import Colour, Ctx, PillowCanvas, Rect, Theme
from vidkit.fx import CardPainter, CardStyle, Dateline, InfoCard, QuestionCard, SourceTag, TwoLayerCard


class FakeCardStyle(CardStyle):
    """Third custom card style proving effects need zero edits for new styles (PRB-9, EPIC-016G)."""

    def fill(self, theme: Theme) -> Colour:
        return (12, 34, 56)

    def outline(self, theme: Theme) -> Colour:
        return (78, 90, 12)

    def ink(self, theme: Theme) -> Colour:
        return (200, 210, 220)

    def accent(self, theme: Theme) -> Colour:
        return (250, 180, 90)

    def stripe_width(self, scale: float) -> int:
        return max(2, round(10 * scale))

    def detail_font_role(self) -> str:
        return "sans"


class FakeCardPainter(CardPainter):
    """Third custom card painter proving InfoCard/QuestionCard/TwoLayerCard need zero edits (PRB-9, EPIC-016G)."""

    def __init__(self) -> None:
        self.drawn = 0

    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines, progress: float, y: float, size: int) -> Rect:
        return Rect(10, 10, 100, 50)

    def paint(self, canvas, ctx: Ctx, lines, progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        self.drawn += 1


class TestFakeCardStyleAndPainter(unittest.TestCase):
    def test_third_card_style_works_with_dateline_and_source_tag_without_modifying_effects(self):
        """CR-5, Criterion 3: Injecting a 3rd CardStyle works on Dateline and SourceTag with zero edits to effects."""
        style = FakeCardStyle()
        ctx = make_ctx()

        dl = Dateline("CUSTOM STYLE", (0.0, 2.0), style=style)
        c1 = PillowCanvas((360, 640), (0, 0, 0))
        dl.draw(c1, 1.0, ctx)
        self.assertIsNotNone(dl.bounds(1.0, ctx, (360, 640)))

        tag = SourceTag("record", "Custom Archive", (0.0, 2.0), country="VN", style=style)
        c2 = PillowCanvas((360, 640), (0, 0, 0))
        tag.draw(c2, 1.0, ctx)
        self.assertIsNotNone(tag.bounds(1.0, ctx, (360, 640)))

    def test_third_card_painter_works_with_all_card_effects_without_modifying_effects(self):
        """CR-5, Criterion 3: Injecting a 3rd CardPainter works on InfoCard, QuestionCard, TwoLayerCard."""
        ctx = make_ctx()
        for cls in (InfoCard, QuestionCard, TwoLayerCard):
            painter = FakeCardPainter()
            card = cls(["Line 1", "Line 2"], (0.0, 2.0), painter=painter)
            c = PillowCanvas((360, 640), (0, 0, 0))
            card.draw(c, 1.0, ctx)
            self.assertEqual(painter.drawn, 1)
            self.assertEqual(card.bounds(1.0, ctx, (360, 640)), Rect(10, 10, 100, 50))
