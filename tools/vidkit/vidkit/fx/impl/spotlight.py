"""FX-03: darkens the frame outside one detail of the picture."""
from __future__ import annotations

from collections import OrderedDict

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
        self._mask_cache: OrderedDict = OrderedDict()
        self._shade_cache: OrderedDict = OrderedDict()

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def _inv_mask(self, w: int, h: int, r: Rect, pad: float, soft: float) -> Image.Image:
        key = (w, h, r.x0, r.y0, r.x1, r.y1, pad, soft)
        hit = self._mask_cache.get(key)
        if hit is not None:
            self._mask_cache.move_to_end(key)
            return hit
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((r.x0 - pad, r.y0 - pad, r.x1 + pad, r.y1 + pad), radius=soft, fill=255)
        mask = mask.resize((max(1, w // 4), max(1, h // 4))).filter(ImageFilter.GaussianBlur(soft / 4)).resize((w, h))
        inv = ImageChops.invert(mask)
        self._mask_cache[key] = inv
        while len(self._mask_cache) > 4:
            self._mask_cache.popitem(last=False)
        return inv

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        r = self._camera.transform_at(t).map_rect(Rect(*self._box))
        pad, soft = self._pad * k, self._soft * k
        skey = (w, h, r.x0, r.y0, r.x1, r.y1, pad, soft, a, self._dim)
        shade = self._shade_cache.get(skey)
        if shade is not None:
            self._shade_cache.move_to_end(skey)
        else:
            inv = self._inv_mask(w, h, r, pad, soft)
            shade = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            shade.putalpha(inv.point(lambda v: int(v * self._dim * a)))
            self._shade_cache[skey] = shade
            while len(self._shade_cache) > 2:
                self._shade_cache.popitem(last=False)
        canvas.composite(shade)

    def clear_cache(self) -> None:
        self._mask_cache.clear()
        self._shade_cache.clear()
