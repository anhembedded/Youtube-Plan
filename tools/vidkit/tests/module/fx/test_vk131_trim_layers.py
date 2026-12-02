"""Module tests: the shape layers draw only the trimmed share of their path (VK-131)."""
import unittest

from vidkit.core import Ctx, PillowCanvas, PillowTextRenderer, Span, Theme
from vidkit.fx import AnchoredShapeLayer, CameraShapeAnchor, DocumentHighlight, HighlightMark, StaticTrim, TrimRange, WriteOnTrim, ShapeAnchor
from vidkit.core import Rect

CTX = Ctx(Theme(), None, None, PillowTextRenderer())
SIZE = (400, 300)


class _FlatAnchor(ShapeAnchor):
    def to_screen(self, camera, t, box, frame_size):
        return Rect(*box)


def _lit(canvas) -> int:
    img = canvas.to_image() if hasattr(canvas, "to_image") else canvas.image
    return img.convert("L").point(lambda v: 255 if v else 0).histogram()[255]


class TestVk131TrimLayers(unittest.TestCase):
    def _shape(self, schedule, t=1.0) -> int:
        layer = AnchoredShapeLayer(None, (100, 80, 300, 220), Span(0.0, 2.0), shape="circle", anchor=_FlatAnchor(), schedule=schedule)
        canvas = PillowCanvas(SIZE, (0, 0, 0))
        layer.draw(canvas, t, CTX)
        return _lit(canvas)

    def test_vk131_circle_draws_less_when_trimmed_and_the_same_when_not(self):
        """VK-131: a half-trimmed circle lights about half the pixels of the full one; no schedule equals trim 0..1."""
        full, half = self._shape(None), self._shape(StaticTrim(TrimRange(0.0, 0.5)))
        self.assertGreater(full, 0)
        self.assertAlmostEqual(half / full, 0.5, delta=0.12)
        self.assertEqual(full, self._shape(StaticTrim(TrimRange(0.0, 1.0))))

    def test_vk131_write_on_grows_over_time(self):
        """VK-131: a circle written on over 1 s lights more pixels at 0.8 s than at 0.3 s."""
        sched = WriteOnTrim(0.0, 1.0)
        self.assertGreater(self._shape(sched, 0.8), self._shape(sched, 0.3))

    def test_vk131_document_mark_write_on_and_unchanged_without_it(self):
        """VK-131: an FX-24 box mark with `write_on` draws less early than late; without the key the drawing is unchanged."""
        def lit(mark, t):
            layer = DocumentHighlight(None, [mark], (0.0, 3.0), edge=0.0)
            canvas = PillowCanvas(SIZE, (0, 0, 0))
            layer.draw(canvas, t, CTX)
            return _lit(canvas)
        box = (0.2, 0.3, 0.8, 0.7)
        written = HighlightMark(box, kind="box", write_on=1.0, ease="linear")
        self.assertLess(lit(written, 0.3), lit(written, 1.2))
        self.assertGreater(lit(HighlightMark(box, kind="box", grow=0.0), 0.5), 0)
        self.assertEqual(lit(HighlightMark(box, kind="box", grow=0.0), 0.5), lit(HighlightMark(box, kind="box", grow=0.0, trim=None, write_on=0.0), 0.5))


if __name__ == "__main__":
    unittest.main()
