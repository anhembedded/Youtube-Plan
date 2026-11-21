"""FX-05: a circular magnified inset of one detail."""
from __future__ import annotations

from collections import OrderedDict

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Crop, Ctx, ImageSampler, Picture, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import check_box, check_positive, ease, fade

__all__ = ["Loupe"]


class Loupe(Overlay):
    """A circle (diameter `size` of the frame width, centred at `anchor`, fractions of the frame) showing the round region of the picture that contains `box`
    (picture pixels) magnified. A ring in the main view marks exactly that region, so what the big circle shows is what the small ring encloses; a line
    joins them. The ring follows the shared camera.

    With no `picture` (and no camera) the loupe magnifies what the layers listed before it have drawn on the frame, for example a typeset card: `box` is then in fractions of
    the frame (0..1), and an optional `to_box` makes the ringed region glide to a second place over the span (VK-81).

    >>> Loupe(None, None, None, (0.1, 0.1, 0.2, 0.2), (0.0, 2.0)).fx_id
    'FX-05'
    """
    fx_id, title = "FX-05", "Loupe inset"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, picture: Picture | None, camera: Camera | None, sampler: ImageSampler | None, box: tuple[float, float, float, float], span: Span | tuple[float, float],
                 size: float = 0.46, anchor: tuple[float, float] = (0.68, 0.76), zoom_in: float = 0.45, edge: float = 0.4, room: float = 1.1,
                 to_box: tuple[float, float, float, float] | None = None) -> None:
        for b in (box, to_box) if to_box is not None else (box,):
            check_box(b, "FX-05")
            if picture is None and not all(0.0 <= v <= 1.0 for v in b):
                raise VidkitError(f"FX-05: the box {tuple(b)} of a loupe on the frame must be fractions of the frame, 0 to 1", fix="write the box as [x0, y0, x1, y1] between 0 and 1")
        self._to_box = to_box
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

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        """The bounding rectangle of the magnified inset circle at `t`."""
        if self.amount(t) <= 0:
            return None
        w, h = size
        grow = ease((t - self._span[0]) / self._zoom_in)
        d = max(8, round(w * self._size * grow))
        cx, cy = round(w * self._anchor[0]), round(h * self._anchor[1])
        r = d / 2
        return Rect(cx - r, cy - r, cx + r, cy + r)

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

    def frame_centre(self, t: float, size: tuple[int, int]) -> tuple[float, float, float]:
        """On a loupe of the frame: the ringed round region at `t`, `(x, y, radius)` in pixels (the box glides to `to_box` over the span)."""
        w, h = size
        u = ease((t - self._span[0]) / (self._span[1] - self._span[0])) if self._to_box is not None else 0.0
        a, b = self._box, self._to_box or self._box
        x0, y0, x1, y1 = (a[i] + (b[i] - a[i]) * u for i in range(4))
        return ((x0 + x1) * w / 2, (y0 + y1) * h / 2, (((x1 - x0) * w) ** 2 + ((y1 - y0) * h) ** 2) ** 0.5 / 2 * self._room)

    def _frame_inset(self, canvas: Canvas, t: float, d: int):
        """The magnified inset cut from what the frame shows now, and the ring that marks it."""
        w, h = canvas.size
        cx, cy, half = self.frame_centre(t, canvas.size)
        side = max(4, min(round(2 * half), w, h))        # the square cut from the frame; moved inside the frame so no corner of the inset is empty
        x0, y0 = min(max(round(cx - side / 2), 0), w - side), min(max(round(cy - side / 2), 0), h - side)
        crop = canvas.image.crop((x0, y0, x0 + side, y0 + side)).convert("RGB")
        return crop.resize((d, d), Image.Resampling.LANCZOS), (cx, cy, half)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        w, h = canvas.size
        grow = ease((t - self._span[0]) / self._zoom_in)
        d = max(8, round(w * self._size * grow))
        if d < 16:
            return
        if self._picture is None:
            inset, spot = self._frame_inset(canvas, t, d)
        else:
            cx, cy, half = self.region()
            inset, spot = self._sampler.sample(self._picture, Crop(cx - half, cy - half, 2 * half), (d, d)), self.ring(t)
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
        rx, ry, rr = spot
        draw.ellipse((rx - rr, ry - rr, rx + rr, ry + rr), outline=ring, width=max(2, round(4 * k)))
        draw.line([(rx, ry), centre], fill=ctx.theme.accent + (round(120 * a),), width=max(1, round(3 * k)))
        canvas.composite(layer)

    def clear_cache(self) -> None:
        """Clears transient sampler and mask caches (PRB-5, EPIC-016F, EPIC-016H)."""
        if self._sampler is not None:
            self._sampler.clear_cache()
        self._mask_cache.clear()
