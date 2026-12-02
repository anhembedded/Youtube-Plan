"""FX-24: timed underline, highlight, and box annotations on archival documents (PRO-006, EPIC-018C)."""
from __future__ import annotations

from collections.abc import Sequence
from types import SimpleNamespace

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Ctx, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from ..models.highlight_mark import HighlightMark
from .drawing import ease, fade
from .ring_mark import draw_ring
from .trim_path import TrimPath
from .trimmed_mark import draw_trimmed, draws_as_path, mark_schedule

__all__ = ["DocumentHighlight", "draw_mark"]


class DocumentHighlight(Overlay):
    """Draws timed underlines, translucent highlight bands, boxes or rings over regions of a document picture following `camera`. With no camera the boxes of the marks are
    fractions of the frame (0..1), so a mark can sit on a clip or a card that has no picture to point at (VK-81).

    >>> DocumentHighlight(None, [HighlightMark((0.1, 0.2, 0.6, 0.3))], (0.0, 2.0)).fx_id
    'FX-24'
    """
    fx_id, title = "FX-24", "Document highlight"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(
        self,
        camera: Camera | None,
        marks: Sequence[HighlightMark],
        span: Span | tuple[float, float],
        dim: float = 0.0,
        edge: float = 0.3,
    ) -> None:
        if not marks:
            raise VidkitError("FX-24 needs at least one highlight mark", fix="add one or more `marks` entries")
        if not 0.0 <= dim <= 1.0:
            raise VidkitError(f"FX-24 `dim` must be between 0 and 1, got {dim}", fix="use dim between 0.0 and 1.0")
        if camera is None and any(not all(0.0 <= v <= 1.0 for v in m.box) for m in marks):
            raise VidkitError("FX-24 marks with no camera must give `box` as fractions of the frame, 0 to 1", fix="write box like [0.4, 0.4, 0.6, 0.7], or give a `camera`")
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

    def detail_at(self, t: float) -> str | None:
        """For `--info`: the length (picture pixels) and drawn share of each mark that is trimmed or written on (VK-131)."""
        trim = TrimPath()
        parts = [f"{m.kind} path={trim.length(trim.outline(m.kind, m.box)):.0f}px drawn={(r := mark_schedule(m).range_at(t)).start:.2f}-{r.end:.2f}" for m in self._marks if draws_as_path(m)]
        return "; ".join(parts) or None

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
        to_frame = self._camera.transform_at(t) if self._camera is not None else SimpleNamespace(map_rect=lambda r: Rect(r.x0 * w, r.y0 * h, r.x1 * w, r.y1 * h))
        layer = Image.new("RGBA", (w, h), (0, 0, 0, round(255 * self._dim * a)) if self._dim > 0 else (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        if self._dim > 0:
            for m in active:
                r = to_frame.map_rect(Rect(*m.box))
                d.rectangle((r.x0, r.y0, r.x1, r.y1), fill=(0, 0, 0, 0))
        for m in active:
            draw_mark(d, m, to_frame, t, a, k, ctx.theme.accent)
        canvas.composite(layer)


def draw_mark(d: ImageDraw.ImageDraw, m: HighlightMark, to_frame, t: float, a: float, k: float, default_colour) -> None:
    """Draws one mark on `d` at `t`: `to_frame` maps picture rectangles to frame pixels (anything with `map_rect`), `a` is the visibility 0..1, `k` the frame scale.

    >>> draw_mark.__name__
    'draw_mark'
    """
    u = 1.0 if m.grow <= 0 else ease((t - m.start) / m.grow)
    if u <= 0:
        return
    r = to_frame.map_rect(Rect(*m.box))
    col = m.colour or default_colour
    if draws_as_path(m):
        draw_trimmed(d, m, r, t, a, k, col)
        return
    if m.kind == "underline":
        y = r.y1 + 3 * k
        d.line((r.x0, y, r.x0 + (r.x1 - r.x0) * u, y), fill=col + (round(255 * a),), width=max(2, round(5 * k)))
    elif m.kind == "highlight":
        d.rectangle((r.x0, r.y0, r.x0 + (r.x1 - r.x0) * u, r.y1), fill=col + (round(95 * a),))
        d.line((r.x0, r.y1, r.x0 + (r.x1 - r.x0) * u, r.y1), fill=col + (round(220 * a),), width=max(1, round(2 * k)))
    elif m.kind == "ring":
        draw_ring(d, r, t - m.start, m.grow, a, k, col)
    else:
        d.rectangle((r.x0, r.y0, r.x1, r.y1), outline=col + (round(230 * a * u),), width=max(2, round(3 * k)))
