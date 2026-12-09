"""Animated inset panel layout for `vidkit.comic` (VK-156)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Picture, Rect, SmoothStep, Span
from vidkit.scene import LayerKind

from ..contracts import PanelFrameLayout
from ..models import ComicError, PanelSpec
from .polygon_panel import _draw_polygon_panel, _polygon_bounds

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
        length = span.end - span.start
        if spec.exit_seconds > length or (spec.exit_seconds > 0 and spec.enter_seconds + spec.exit_seconds > length):
            raise ComicError(f"`enter_seconds` {spec.enter_seconds} and `exit_seconds` {spec.exit_seconds} do not fit the {length:.3f} s the panel is shown",
                             fix="shorten them so that `enter_seconds + exit_seconds` is at most the length of the layer, or lengthen the layer")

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
        sp = self._spec
        entering = sp.enter_seconds > 0 and (sp.enter_offset != (0.0, 0.0) or sp.enter_scale != 1.0)
        leaving = sp.exit_seconds > 0 and (sp.exit_offset != (0.0, 0.0) or sp.exit_scale != 1.0)
        return entering or leaving

    def panel_polygon(self, t: float, size: tuple[int, int]) -> tuple[tuple[float, float], ...]:
        w, h = size
        sp = self._spec
        u = 1.0 if sp.enter_seconds <= 0 else min(1.0, max(0.0, (t - self._span.start) / sp.enter_seconds))
        rem = 1.0 - self._easing.value(u)
        dx, dy, scale = sp.enter_offset[0] * rem * w, sp.enter_offset[1] * rem * h, 1.0 + (sp.enter_scale - 1.0) * rem
        if sp.exit_seconds > 0:
            e = self._easing.value(min(1.0, max(0.0, (t - (self._span.end - sp.exit_seconds)) / sp.exit_seconds)))
            dx, dy, scale = dx + sp.exit_offset[0] * e * w, dy + sp.exit_offset[1] * e * h, scale * (1.0 + (sp.exit_scale - 1.0) * e)
        pts = [(p.x * w, p.y * h) for p in sp.polygon]
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        return tuple((cx + (x - cx) * scale + dx, cy + (y - cy) * scale + dy) for x, y in pts)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if not self.active(t):
            return None
        return _polygon_bounds(self.panel_polygon(t, size), size)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        _draw_polygon_panel(self._picture, self.panel_polygon(t, canvas.size), self._spec, canvas)
