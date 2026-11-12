"""FX-04: a measuring bracket beside an object with its size."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Ctx, Rect, TextStyle

from ..contracts.overlay import Overlay
from .drawing import ease, fade

__all__ = ["ScaleBracket"]


class ScaleBracket(Overlay):
    """A bracket with end caps along the left and right sides of `box` (picture pixels), growing from the top over `grow` seconds, with `label` between
    them (for example "26.8 cm"). It follows the shared camera.

    >>> ScaleBracket(None, (0, 0, 10, 10), "10 cm", (0.0, 2.0)).fx_id
    'FX-04'
    """
    fx_id, title = "FX-04", "Scale bracket"
    kind, source, text = "overlay", "", ""

    def __init__(self, camera: Camera, box: tuple[float, float, float, float], label: str, span: tuple[float, float], grow: float = 0.7, edge: float = 0.4) -> None:
        self._camera, self._box, self._label, self._span, self._grow, self._edge = camera, box, label, span, grow, edge

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> tuple[float, float]:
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
        draw, col, cap, gap, line = ImageDraw.Draw(layer), ctx.theme.accent + (round(255 * a),), 28 * k, 36 * k, max(2, round(5 * k))
        y1 = r.y0 + (r.y1 - r.y0) * grown
        for x, sign in ((r.x0 - gap, -1), (r.x1 + gap, 1)):
            draw.line([(x, r.y0), (x, y1)], fill=col, width=line)
            draw.line([(x, r.y0), (x + sign * -cap, r.y0)], fill=col, width=line)
            if grown >= 1:
                draw.line([(x, r.y1), (x + sign * -cap, r.y1)], fill=col, width=line)
        canvas.composite(layer)
        font = ctx.fonts.load(max(8, round(44 * k)), bold=True)
        style = TextStyle(ctx.theme.accent, round(255 * a * grown), ctx.theme.stroke, max(1, round(3 * k)))
        canvas.composite(ctx.text.render(canvas.size, self._label, font, ((r.x0 + r.x1) / 2, r.y0 - 70 * k), style))
