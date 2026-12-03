"""Panel-breaking popout layer for `vidkit.comic` (VK-156)."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Canvas, Ctx, Picture, Rect, Span
from vidkit.scene import Layer, LayerKind

from ..contracts import PanelFrameLayout

__all__ = ["PanelBreakingLayer"]


class PanelBreakingLayer(Layer):
    """Draws a clipped comic panel and composites an RGBA foreground cutout breaking past its border.

    >>> from PIL import Image
    >>> from vidkit.core import Picture, Span
    >>> from ..models import PanelSpec, PolygonPoint
    >>> from .polygon_panel import PolygonPanelLayout
    >>> p = Picture(Image.new("RGBA", (8, 8)), (0, 0, 0))
    >>> pts = (PolygonPoint(0.0, 0.0), PolygonPoint(1.0, 0.0), PolygonPoint(1.0, 1.0))
    >>> PanelBreakingLayer(PolygonPanelLayout(p, PanelSpec("inset", pts), Span(0.0, 1.0)), p, Span(0.0, 1.0)).source
    'MasterFrame'
    """

    def __init__(self, panel: PanelFrameLayout, cutout: Picture, span: Span, source: str = "MasterFrame") -> None:
        self._panel = panel
        self._cutout = cutout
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

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if not self.active(t):
            return None
        return Rect(0.0, 0.0, float(size[0]), float(size[1]))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        self._panel.draw(canvas, t, ctx)
        w, h = canvas.size
        fg = self._cutout.image.convert("RGBA")
        if fg.size != (w, h):
            fg = fg.resize((w, h), Image.Resampling.LANCZOS)
        canvas.composite(fg)
