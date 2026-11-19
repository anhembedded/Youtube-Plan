"""FX-05: a circular magnified inset of one detail."""
from __future__ import annotations

from collections import OrderedDict

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Crop, Ctx, ImageSampler, Picture, Span
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import check_box, check_positive, ease, fade

__all__ = ["Loupe"]


class Loupe(Overlay):
    """A circle (diameter `size` of the frame width, centred at `anchor`, fractions of the frame) showing the round region of the picture that contains `box`
    (picture pixels) magnified. A ring in the main view marks exactly that region, so what the big circle shows is what the small ring encloses; a line
    joins them. The ring follows the shared camera.

    >>> Loupe(None, None, None, (0, 0, 10, 10), (0.0, 2.0)).fx_id
    'FX-05'
    """
    fx_id, title = "FX-05", "Loupe inset"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, picture: Picture, camera: Camera, sampler: ImageSampler, box: tuple[float, float, float, float], span: Span | tuple[float, float],
                 size: float = 0.46, anchor: tuple[float, float] = (0.68, 0.76), zoom_in: float = 0.45, edge: float = 0.4, room: float = 1.1) -> None:
        check_box(box, "FX-05")
        check_positive(zoom_in, "zoom_in", "FX-05")
        self._picture, self._camera, self._sampler, self._box, self._span = picture, camera, sampler, box, Span.from_value(span)
        self._size, self._anchor, self._zoom_in, self._edge, self._room = size, anchor, zoom_in, edge, room
        self._mask_cache: OrderedDict = OrderedDict()

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def region(self) -> tuple[float, float, float]:
        """The round region the inset shows, `(cx, cy, radius)` in picture pixels: centred on the box, just large enough to hold all of it."""
        x0, y0, x1, y1 = self._box
        return ((x0 + x1) / 2, (y0 + y1) / 2, ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 2 * self._room)

    def ring(self, t: float) -> tuple[float, float, float]:
        """Where that region is in the frame at `t`, `(x, y, radius)` in pixels (it follows the camera)."""
        cx, cy, r = self.region()
        to_frame = self._camera.transform_at(t)
        x, y = to_frame.apply_point(cx, cy)
        return (x, y, abs(to_frame.apply_point(cx + r, cy)[0] - x))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        w, h = canvas.size
        grow = ease((t - self._span[0]) / self._zoom_in)
        d = max(8, round(w * self._size * grow))
        if d < 16:
            return
        cx, cy, half = self.region()
        inset = self._sampler.sample(self._picture, Crop(cx - half, cy - half, 2 * half), (d, d))
        mkey = (d, a)
        circle_mask = self._mask_cache.get(mkey)
        if circle_mask is not None:
            self._mask_cache.move_to_end(mkey)
        else:
            mask = Image.new("L", (d * 3, d * 3), 0)
            ImageDraw.Draw(mask).ellipse((0, 0, d * 3 - 1, d * 3 - 1), fill=round(255 * a))
            circle_mask = mask.resize((d, d), Image.Resampling.LANCZOS)
            self._mask_cache[mkey] = circle_mask
            while len(self._mask_cache) > 4:
                self._mask_cache.popitem(last=False)
        layer, centre = Image.new("RGBA", (w, h), (0, 0, 0, 0)), (round(w * self._anchor[0]), round(h * self._anchor[1]))
        inset_img = inset.image if hasattr(inset, "image") else inset
        layer.paste(inset_img, (centre[0] - d // 2, centre[1] - d // 2), circle_mask)
        draw, k = ImageDraw.Draw(layer), w / ctx.theme.reference_width
        ring = ctx.theme.accent + (round(255 * a),)
        draw.ellipse((centre[0] - d // 2, centre[1] - d // 2, centre[0] + d // 2, centre[1] + d // 2), outline=ring, width=max(2, round(6 * k)))
        rx, ry, rr = self.ring(t)
        draw.ellipse((rx - rr, ry - rr, rx + rr, ry + rr), outline=ring, width=max(2, round(4 * k)))
        draw.line([(rx, ry), centre], fill=ctx.theme.accent + (round(120 * a),), width=max(1, round(3 * k)))
        canvas.composite(layer)

    def clear_cache(self) -> None:
        """Clears transient sampler and mask caches (PRB-5, EPIC-016F, EPIC-016H)."""
        self._sampler.clear_cache()
        self._mask_cache.clear()
