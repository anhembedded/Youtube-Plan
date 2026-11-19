"""FX-03: darkens the frame outside one detail of the picture."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from vidkit.core import Camera, Canvas, Ctx, Rect, Span
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import check_box, fade

__all__ = ["Spotlight"]


class Spotlight(Overlay):
    """Everything outside `box` (picture pixels) is dimmed by `dim` while the voice names that detail; the box follows the shared camera (VK-06).
    `pad` and `soft` are in pixels of the theme's reference frame and scale with the real frame.

    >>> Spotlight(None, (0, 0, 10, 10), (0.0, 2.0)).fx_id
    'FX-03'
    """
    fx_id, title = "FX-03", "Spotlight"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, camera: Camera, box: tuple[float, float, float, float], span: Span | tuple[float, float], dim: float = 0.6, pad: float = 24,
                 soft: float = 36, edge: float = 0.4) -> None:
        check_box(box, "FX-03")
        self._camera, self._box, self._span, self._dim, self._pad, self._soft, self._edge = camera, box, Span.from_value(span), dim, pad, soft, edge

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
        pad, soft = self._pad * k, self._soft * k
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((r.x0 - pad, r.y0 - pad, r.x1 + pad, r.y1 + pad), radius=soft, fill=255)
        mask = mask.resize((max(1, w // 4), max(1, h // 4))).filter(ImageFilter.GaussianBlur(soft / 4)).resize((w, h))
        shade = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        shade.putalpha(ImageChops.invert(mask).point(lambda v: int(v * self._dim * a)))
        canvas.composite(shade)
