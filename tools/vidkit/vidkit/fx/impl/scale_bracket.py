"""FX-04: a measuring bracket beside an object with its size."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Ctx, Rect, Span, TextStyle
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import check_box, check_positive, ease, fade

__all__ = ["ScaleBracket"]


class ScaleBracket(Overlay):
    """A measuring line along `box` (picture pixels) with end caps, growing over `grow` seconds, and `label` (for example "26.8 cm") next to it. With
    `horizontal` (the default) the line runs under the box for a long object; otherwise two vertical lines run down the sides of the box. It follows the
    shared camera.

    >>> ScaleBracket(None, (0, 0, 10, 10), "10 cm", (0.0, 2.0)).fx_id
    'FX-04'
    """
    fx_id, title = "FX-04", "Scale bracket"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, camera: Camera, box: tuple[float, float, float, float], label: str, span: Span | tuple[float, float], grow: float = 0.9, edge: float = 0.4,
                 horizontal: bool = True) -> None:
        check_box(box, "FX-04")
        check_positive(grow, "grow", "FX-04")
        self._camera, self._box, self._label, self._span, self._grow, self._edge, self._horizontal = camera, box, label, Span.from_value(span), grow, edge, horizontal

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        r = self._camera.transform_at(t).map_rect(Rect(*self._box))
        grown = ease((t - self._span[0]) / self._grow)
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        col, line = ctx.theme.accent + (round(255 * a),), max(4, round(8 * k))
        label_at = self._horizontal_line(ImageDraw.Draw(layer), r, grown, col, line, k) if self._horizontal else self._side_lines(ImageDraw.Draw(layer), r, grown, col, line, k)
        canvas.composite(layer)
        font = ctx.fonts.load(max(8, round(70 * k)), bold=True)
        style = TextStyle(ctx.theme.accent, round(255 * a * grown), ctx.theme.stroke, max(2, round(5 * k)))
        canvas.composite(ctx.text.render(canvas.size, self._label, font, label_at, style))

    @staticmethod
    def _horizontal_line(draw: ImageDraw.ImageDraw, r: Rect, grown: float, col, line: int, k: float) -> tuple[float, float]:
        y, cap = r.y1 + 70 * k, 38 * k
        x1 = r.x0 + (r.x1 - r.x0) * grown
        draw.line([(r.x0, y), (x1, y)], fill=col, width=line)
        draw.line([(r.x0, y - cap), (r.x0, y + cap)], fill=col, width=line)
        if grown >= 1:
            draw.line([(r.x1, y - cap), (r.x1, y + cap)], fill=col, width=line)
        return ((r.x0 + r.x1) / 2, y + 90 * k)

    @staticmethod
    def _side_lines(draw: ImageDraw.ImageDraw, r: Rect, grown: float, col, line: int, k: float) -> tuple[float, float]:
        cap, gap = 38 * k, 40 * k
        y1 = r.y0 + (r.y1 - r.y0) * grown
        for x, sign in ((r.x0 - gap, 1), (r.x1 + gap, -1)):
            draw.line([(x, r.y0), (x, y1)], fill=col, width=line)
            draw.line([(x, r.y0), (x + sign * cap, r.y0)], fill=col, width=line)
            if grown >= 1:
                draw.line([(x, r.y1), (x + sign * cap, r.y1)], fill=col, width=line)
        return ((r.x0 + r.x1) / 2, r.y0 - 80 * k)
