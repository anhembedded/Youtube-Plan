"""Shared contract test for CardPainter implementations (VK-47, VK-69)."""
from __future__ import annotations

import unittest

from tests.contracts import check_samples
from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Rect
from vidkit.fx import BareCardPainter, CardLine, ColumnCardPainter, CardPainter, EditorialCardPainter, LabelCardPainter, PanelCardPainter

SAMPLES = {
    PanelCardPainter: lambda: PanelCardPainter(),
    LabelCardPainter: lambda: LabelCardPainter(),
    EditorialCardPainter: lambda: EditorialCardPainter(),
    BareCardPainter: lambda: BareCardPainter(),
    ColumnCardPainter: lambda: ColumnCardPainter(PanelCardPainter(), 0.0, 1.0),
}

LINES = [
    CardLine("FIG. 1", "accent"),
    CardLine("CỔ VẬT HOÀNG CUNG", "title"),
    CardLine("", "rule"),
    CardLine("Bản vẽ chi tiết từ hồ sơ bảo tàng", "body"),
]


class TestCardPainterContract(unittest.TestCase):
    def test_every_card_painter_satisfies_contract(self):
        """VK-47, VK-69: every CardPainter computes a valid box and paints on canvas according to amount."""
        ctx = make_ctx()
        size = (540, 960)
        for cls, painter in check_samples(self, CardPainter, SAMPLES):
            with self.subTest(cls.__name__):
                box = painter.box(size, ctx, LINES, 1.0, 0.4, 48)
                self.assertIsInstance(box, Rect)
                self.assertGreater(box.x1, box.x0)
                self.assertGreater(box.y1, box.y0)

                # Painting with amount=0 leaves canvas unchanged
                blank = PillowCanvas(size, (20, 20, 20))
                zero = PillowCanvas(size, (20, 20, 20))
                painter.paint(zero, ctx, LINES, 1.0, 0.0, 0.4, 48, None)
                self.assertEqual(zero.image.tobytes(), blank.image.tobytes())

                # Painting with amount=1.0 changes canvas pixels
                active = PillowCanvas(size, (20, 20, 20))
                painter.paint(active, ctx, LINES, 1.0, 1.0, 0.4, 48, None)
                self.assertNotEqual(active.image.tobytes(), blank.image.tobytes())
