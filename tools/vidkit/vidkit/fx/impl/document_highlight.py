"""FX-24: timed underline, highlight, and box annotations on archival documents (PRO-006, EPIC-018C)."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Ctx, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from ..models.highlight_mark import HighlightMark
from .drawing import ease, fade

__all__ = ["DocumentHighlight"]


class DocumentHighlight(Overlay):
    """Draws timed underlines, translucent highlight bands, or boxes over regions of a document picture following `camera`.

    >>> DocumentHighlight(None, [HighlightMark((0, 0, 100, 30))], (0.0, 2.0)).fx_id
    'FX-24'
    """
    fx_id, title = "FX-24", "Document highlight"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(
        self,
        camera: Camera,
        marks: Sequence[HighlightMark],
        span: Span | tuple[float, float],
        dim: float = 0.0,
        edge: float = 0.3,
    ) -> None:
        if not marks:
            raise VidkitError("FX-24 needs at least one highlight mark", fix="add one or more `marks` entries")
        if not 0.0 <= dim <= 1.0:
            raise VidkitError(f"FX-24 `dim` must be between 0 and 1, got {dim}", fix="use dim between 0.0 and 1.0")
        self._camera = camera
        self._marks = tuple(marks)
        self._span = Span.from_value(span)
        self._dim = dim
        self._edge = edge

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def _active_marks(self, t: float) -> list[HighlightMark]:
        return [m for m in self._marks if t >= m.start and (m.until is None or t < m.until)]

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        active = self._active_marks(t)
        if not active:
            return
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        to_frame = self._camera.transform_at(t)
        layer = Image.new("RGBA", (w, h), (0, 0, 0, round(255 * self._dim * a)) if self._dim > 0 else (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        if self._dim > 0:
            for m in active:
                r = to_frame.map_rect(Rect(*m.box))
                d.rectangle((r.x0, r.y0, r.x1, r.y1), fill=(0, 0, 0, 0))
        for m in active:
            self._draw_mark(d, m, to_frame, t, a, k, ctx.theme.accent)
        canvas.composite(layer)

    @staticmethod
    def _draw_mark(d: ImageDraw.ImageDraw, m: HighlightMark, to_frame, t: float, a: float, k: float, default_colour) -> None:
        u = 1.0 if m.grow <= 0 else ease((t - m.start) / m.grow)
        if u <= 0:
            return
        r = to_frame.map_rect(Rect(*m.box))
        col = m.colour or default_colour
        if m.kind == "underline":
            y = r.y1 + 3 * k
            d.line((r.x0, y, r.x0 + (r.x1 - r.x0) * u, y), fill=col + (round(255 * a),), width=max(2, round(5 * k)))
        elif m.kind == "highlight":
            d.rectangle((r.x0, r.y0, r.x0 + (r.x1 - r.x0) * u, r.y1), fill=col + (round(95 * a),))
            d.line((r.x0, r.y1, r.x0 + (r.x1 - r.x0) * u, r.y1), fill=col + (round(220 * a),), width=max(1, round(2 * k)))
        else:
            d.rectangle((r.x0, r.y0, r.x1, r.y1), outline=col + (round(230 * a * u),), width=max(2, round(3 * k)))
