"""Animated inset panel layout for `vidkit.comic` (VK-156)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Picture, Rect, SmoothStep, Span
from vidkit.scene import LayerKind

from ..contracts import PanelFrameLayout
from ..models import PanelSpec
from .polygon_panel import _draw_polygon_panel

__all__ = ["InsetPanelLayer"]


class InsetPanelLayer(PanelFrameLayout):
    """Inset comic panel that slides smoothly into its target polygon over `spec.enter_seconds`.

    >>> from PIL import Image
    >>> from vidkit.core import Picture, Span
    >>> from ..models import PolygonPoint
    >>> pts = (PolygonPoint(0.0, 0.0), PolygonPoint(1.0, 0.0), PolygonPoint(1.0, 1.0))
    >>> InsetPanelLayer(Picture(Image.new("RGBA", (8, 8)), (0, 0, 0)), PanelSpec("inset", pts), Span(0.0, 1.0)).moving
    False
    """

    def __init__(self, picture: Picture, spec: PanelSpec, span: Span, source: str = "MasterFrame") -> None:
        self._picture = picture
        self._spec = spec
        self._span = span
        self._source = source
        self._easing = SmoothStep()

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

    @property
    def moving(self) -> bool:
        return self._spec.enter_seconds > 0 and self._spec.enter_offset != (0.0, 0.0)

    def panel_polygon(self, t: float, size: tuple[int, int]) -> tuple[tuple[float, float], ...]:
        w, h = size
        u = 1.0 if self._spec.enter_seconds <= 0 else min(1.0, max(0.0, (t - self._span.start) / self._spec.enter_seconds))
        rem = 1.0 - self._easing.value(u)
        dx = self._spec.enter_offset[0] * rem * w
        dy = self._spec.enter_offset[1] * rem * h
        return tuple((p.x * w + dx, p.y * h + dy) for p in self._spec.polygon)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if not self.active(t):
            return None
        pts = self.panel_polygon(t, size)
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        w, h = size
        return Rect(max(0.0, min(xs)), max(0.0, min(ys)), min(float(w), max(xs)), min(float(h), max(ys)))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        _draw_polygon_panel(self._picture, self.panel_polygon(t, canvas.size), self._spec, canvas)
