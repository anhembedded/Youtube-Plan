"""AnchoredShapeLayer: draws callout circle/arrow + label anchored to a subject box (VK-119)."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Ctx, Rect, Span, TextStyle
from vidkit.scene import Layer, LayerKind

from ..contracts.shape_anchor import ShapeAnchor

__all__ = ["AnchoredShapeLayer", "CameraShapeAnchor"]


class CameraShapeAnchor(ShapeAnchor):
    """Projects source-image `(x0, y0, x1, y1)` through `Camera.box_at(t)` to screen `Rect`.

    >>> CameraShapeAnchor.to_screen.__name__
    'to_screen'
    """

    def to_screen(self, camera: Camera, t: float, box: tuple[float, float, float, float],
                  frame_size: tuple[int, int]) -> Rect:
        return camera.transform_at(t).map_rect(Rect(*box))


class AnchoredShapeLayer(Layer):
    """Draws a circle or arrow + optional label anchored to a subject box.

    >>> AnchoredShapeLayer.kind.fget.__name__
    'kind'
    """

    def __init__(self, camera: Camera, box: tuple[float, float, float, float], span: Span,
                 shape: str = "circle", label: str = "", colour: tuple[int, int, int] = (230, 190, 90),
                 anchor: ShapeAnchor | None = None) -> None:
        self._cam, self._box, self._span = camera, box, span
        self._shape, self._label, self._colour = shape, label, colour
        self._anchor = anchor or CameraShapeAnchor()

    @property
    def kind(self) -> LayerKind: return LayerKind.OVERLAY
    @property
    def span(self) -> Span: return self._span
    @property
    def source(self) -> str: return ""
    @property
    def text(self) -> str: return self._label
    @property
    def moving(self) -> bool: return True

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return self._anchor.to_screen(self._cam, t, self._box, size)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        r = self._anchor.to_screen(self._cam, t, self._box, canvas.size)
        overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        col = (*self._colour, 235)
        if self._shape == "arrow":
            mx, my = (r.x0 + r.x1) / 2.0, r.y0
            draw.line([(mx, max(0.0, my - 40.0)), (mx, my)], fill=col, width=4)
        else:
            draw.ellipse([r.x0, r.y0, r.x1, r.y1], outline=col, width=4)
        canvas.composite(overlay)
        if self._label:
            style = TextStyle(self._colour)
            font = ctx.fonts.load_role("body", 24)
            patch = ctx.text.render(canvas.size, self._label, font, ((r.x0 + r.x1) / 2.0, max(16.0, r.y0 - 16.0)), style)
            canvas.composite(patch)
