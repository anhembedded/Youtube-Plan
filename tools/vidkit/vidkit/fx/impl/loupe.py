"""FX-05: a circular magnified inset of one detail."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Crop, Ctx, ImageSampler, Picture, Rect

from ..contracts.overlay import Overlay
from .drawing import ease, fade

__all__ = ["Loupe"]


class Loupe(Overlay):
    """A circle (diameter `size` of the frame width, centred at `anchor`, fractions of the frame) showing `box` (picture pixels) magnified; a ring joins it
    to the detail's place in the frame, which follows the shared camera.

    >>> Loupe(None, None, None, (0, 0, 10, 10), (0.0, 2.0)).fx_id
    'FX-05'
    """
    fx_id, title = "FX-05", "Loupe inset"
    kind, source, text = "overlay", "", ""

    def __init__(self, picture: Picture, camera: Camera, sampler: ImageSampler, box: tuple[float, float, float, float], span: tuple[float, float],
                 size: float = 0.46, anchor: tuple[float, float] = (0.68, 0.76), zoom_in: float = 0.45, edge: float = 0.4) -> None:
        self._picture, self._camera, self._sampler, self._box, self._span = picture, camera, sampler, box, span
        self._size, self._anchor, self._zoom_in, self._edge = size, anchor, zoom_in, edge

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
        grow = ease((t - self._span[0]) / self._zoom_in)
        d = max(8, round(w * self._size * grow))
        if d < 16:
            return
        x0, y0, x1, y1 = self._box
        half = max(x1 - x0, y1 - y0) / 2 * 1.15
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        inset = self._sampler.sample(self._picture, Crop(cx - half, cy - half, 2 * half), (d, d))
        mask = Image.new("L", (d * 3, d * 3), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, d * 3 - 1, d * 3 - 1), fill=round(255 * a))
        layer, centre = Image.new("RGBA", (w, h), (0, 0, 0, 0)), (round(w * self._anchor[0]), round(h * self._anchor[1]))
        layer.paste(inset, (centre[0] - d // 2, centre[1] - d // 2), mask.resize((d, d), Image.Resampling.LANCZOS))
        draw, k = ImageDraw.Draw(layer), w / ctx.theme.reference_width
        ring = ctx.theme.accent + (round(255 * a),)
        draw.ellipse((centre[0] - d // 2, centre[1] - d // 2, centre[0] + d // 2, centre[1] + d // 2), outline=ring, width=max(2, round(6 * k)))
        r = self._camera.transform_at(t).map_rect(Rect(*self._box))
        mid = ((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        draw.ellipse((mid[0] - 22 * k, mid[1] - 22 * k, mid[0] + 22 * k, mid[1] + 22 * k), outline=ring, width=max(2, round(4 * k)))
        draw.line([mid, centre], fill=ctx.theme.accent + (round(120 * a),), width=max(1, round(3 * k)))
        canvas.composite(layer)
