"""Polygon panel clipping and border layout for `vidkit.comic` (VK-156)."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Picture, Rect, Span
from vidkit.scene import LayerKind

from ..contracts import PanelFrameLayout
from ..models import PanelSpec
from .panel_content import fit_panel_content

__all__ = ["PolygonPanelLayout"]


def _draw_polygon_panel(
    picture: Picture,
    poly: tuple[tuple[float, float], ...],
    spec: PanelSpec,
    canvas: Canvas,
) -> None:
    w, h = canvas.size
    src = picture.image.convert("RGBA")
    if spec.placement == "panel":
        placed = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        fitted = fit_panel_content(src, poly, spec.focal, spec.zoom, (w, h))
        if fitted is not None:
            placed.paste(fitted[0], fitted[1])
    else:
        placed = src if src.size == (w, h) else src.resize((w, h), Image.Resampling.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    clipped = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    clipped.paste(placed, (0, 0), mask)
    bw = max(0, round(spec.border_width_ratio * min(w, h)))
    if bw > 0:
        ImageDraw.Draw(clipped).line(list(poly) + [poly[0]], fill=(*spec.border_colour, 255), width=bw, joint="curve")
    canvas.composite(clipped)


def _polygon_bounds(pts: tuple[tuple[float, float], ...], size: tuple[int, int]) -> Rect:
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    w, h = size
    return Rect(max(0.0, min(xs)), max(0.0, min(ys)), min(float(w), max(xs)), min(float(h), max(ys)))


class PolygonPanelLayout(PanelFrameLayout):
    """Clips a pre-loaded `Picture` to a normalized polygon panel with clean alpha and border.

    >>> from PIL import Image
    >>> from vidkit.core import Picture, Span
    >>> from ..models import PolygonPoint
    >>> pts = (PolygonPoint(0.0, 0.0), PolygonPoint(1.0, 0.0), PolygonPoint(1.0, 1.0))
    >>> PolygonPanelLayout(Picture(Image.new("RGBA", (8, 8)), (0, 0, 0)), PanelSpec("inset", pts), Span(0.0, 1.0)).source
    'MasterFrame'
    """

    def __init__(self, picture: Picture, spec: PanelSpec, span: Span, source: str = "MasterFrame") -> None:
        self._picture = picture
        self._spec = spec
        self._span = span
        self._source = source

    @property
    def kind(self) -> LayerKind:
        return LayerKind.IMAGE if self._source else LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def text(self) -> str:
        return ""

    def panel_polygon(self, t: float, size: tuple[int, int]) -> tuple[tuple[float, float], ...]:
        w, h = size
        return tuple((p.x * w, p.y * h) for p in self._spec.polygon)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if not self.active(t):
            return None
        return _polygon_bounds(self.panel_polygon(t, size), size)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        _draw_polygon_panel(self._picture, self.panel_polygon(t, canvas.size), self._spec, canvas)
