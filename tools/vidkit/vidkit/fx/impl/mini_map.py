"""FX-23: a small copy of the whole picture with a gold window that follows the camera (VK-75, D-124)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Ctx, ImagePatch, Picture, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import fade
from .ink_cache import cached_layer

__all__ = ["MiniMap"]

MIN_SHARE = 0.006        # the narrowest the window is drawn, as a share of the strip, so a tight zoom on a very long picture still shows


class MiniMap(Overlay):
    """The whole `picture` as a thin strip near the top of the frame, drawn once and reused, and over it a gold window that marks the part the shared `camera` shows now, so a viewer
    of a very long picture (a scroll) always knows where they are. The picture is not flipped: the window moves the way the camera moves. With `labels` the two ends of the strip are
    named under it (left end, right end), plain text with the theme's thin outline (D-121). The strip is `width` times the frame width and `top` times the frame height from the top;
    sizes follow the frame width on a vertical frame and its height on a horizontal one. It fades in and out over the span, so a scene turns it off by choosing the span. With `view` (the left and right edge in picture pixels) the window is fixed instead of following a camera: it marks where a still picture lies on the long one.

    >>> MiniMap(None, None, (0.0, 4.0), view=(0, 10)).fx_id
    'FX-23'
    """
    fx_id, title = "FX-23", "Mini map"
    kind, source = LayerKind.TEXT, ""

    def __init__(self, camera: Camera | None, picture: Picture, span: Span | tuple[float, float], labels: Sequence[str] | None = None, width: float = 0.8, top: float = 0.078,
                 edge: float = 0.4, view: tuple[float, float] | None = None, align: str = "center") -> None:
        if camera is None and view is None:
            raise VidkitError("the mini map has neither a camera to follow nor a fixed `view`", fix="give the scene's camera, or `view` as the left and right edge (picture pixels) of the part to mark")
        if view is not None and not 0 <= view[0] < view[1]:
            raise VidkitError(f"the mini map `view` is {tuple(view)}", fix="write the left and right edge in picture pixels, left smaller than right")
        if not 0.2 <= width <= 1.0:
            raise VidkitError(f"the mini map `width` is {width}", fix="use a share of the frame width between 0.2 and 1.0")
        if not 0.0 <= top <= 0.9:
            raise VidkitError(f"the mini map `top` is {top}", fix="use a share of the frame height between 0 and 0.9")
        if align not in ("left", "center", "right"):
            raise VidkitError(f"the mini map `align` is {align!r}", fix="use 'left', 'center' or 'right'")
        if labels is not None and (isinstance(labels, str) or len(labels) != 2):
            raise VidkitError(f"the mini map `labels` needs exactly two names (left end, right end), got {len(labels)}", fix="write two names, for example [\"THÁI SƠN\", \"TẾ NAM\"]")
        self._cache: OrderedDict = OrderedDict()
        self._work: dict[tuple[int, int], Image.Image] = {}
        self._camera, self._picture, self._span, self._width, self._top, self._edge, self._view, self._align = camera, picture, Span.from_value(span), width, top, edge, view, align
        self._labels = tuple(str(x).strip() for x in labels) if labels else ()

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    @property
    def static_spans(self) -> tuple[Span, ...]:
        if self._view is None:
            return ()
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    @property
    def text(self) -> str:
        return " ".join(self._labels)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def window(self, t: float) -> tuple[float, float]:
        """The left and right edge of the part the camera shows at `t`, as shares of the picture's width (0 left, 1 right): inside 0 to 1 and never narrower than `MIN_SHARE`.

        >>> from vidkit.core import Crop
        >>> class Fixed:
        ...     def crop_at(self, t): return Crop(10, 0, 20)
        >>> MiniMap(Fixed(), Picture(Image.new("RGB", (100, 10)), (0, 0, 0)), (0.0, 1.0)).window(0.0)
        (0.1, 0.3)
        """
        iw = self._picture.image.width
        left, right = self._view if self._view is not None else (lambda c: (c.left, c.left + c.width))(self._camera.crop_at(t))
        a, b = min(max(left / iw, 0.0), 1.0), min(max(right / iw, 0.0), 1.0)
        if b - a < MIN_SHARE:
            a = min(max((a + b) / 2 - MIN_SHARE / 2, 0.0), 1.0 - MIN_SHARE)
            b = a + MIN_SHARE
        return a, b

    def _rows(self, t: float, size: tuple[int, int]) -> tuple[float, float]:
        """The top and bottom of the part the camera shows, as shares of the picture's height (the crop is as high as the frame's shape makes it, so the camera must be built for the shape of the frame it is drawn on)."""
        if self._view is not None:
            return 0.0, 1.0
        crop, ih = self._camera.crop_at(t), self._picture.image.height
        return min(max(crop.top / ih, 0.0), 1.0), min(max((crop.top + crop.width * size[1] / size[0]) / ih, 0.0), 1.0)

    def _geometry(self, size: tuple[int, int], ctx: Ctx) -> tuple[float, Rect]:
        """The scale of the frame and the strip's rectangle."""
        w, h = size
        k = w / ctx.theme.reference_width if h > w else h / ctx.theme.reference_width
        sw = max(8, round(self._width * w))
        sh = max(4, round(sw * self._picture.image.height / self._picture.image.width))
        if sh > 0.3 * h:
            raise VidkitError(f"the mini map strip would be {sh} px tall on a frame {h} px tall: the picture is not long and low enough", fix="use a long picture such as a scroll, or a smaller `width`")
        pad = round(0.05 * w)
        x = pad if self._align == "left" else (w - sw - pad if self._align == "right" else (w - sw) // 2)
        y = round(self._top * h)
        return k, Rect(x, y, x + sw, y + sh)

    def _strip(self, strip: Rect) -> Image.Image:
        """The picture reduced to the strip's size, laid on its own backdrop colour when it has transparency."""
        small = self._picture.image.resize((round(strip.width), round(strip.height)), Image.Resampling.LANCZOS, reducing_gap=2.0)
        if small.mode == "RGB":
            return small
        rgba = small.convert("RGBA")
        flat = Image.new("RGB", rgba.size, self._picture.backdrop)
        flat.paste(rgba, (0, 0), rgba)
        return flat

    def _base(self, size: tuple[int, int], ctx: Ctx) -> Image.Image:
        """The strip, its thin frame and the two labels, drawn once per frame size and context (EPIC-014A)."""
        return cached_layer(self._cache, size, (ctx.theme, ctx.fonts, ctx.text), lambda: self._draw_base(size, ctx), 2)

    def _draw_base(self, size: tuple[int, int], ctx: Ctx) -> Image.Image:
        k, strip = self._geometry(size, ctx)
        th, stroke = ctx.theme, max(1, round(3 * k))
        layer = Image.new("RGBA", size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        box = (round(strip.x0), round(strip.y0), round(strip.x1), round(strip.y1))
        d.rectangle((box[0] - 2 * stroke, box[1] - 2 * stroke, box[2] + 2 * stroke - 1, box[3] + 2 * stroke - 1), fill=th.stroke + (255,))      # the same dark outline as the text, so the strip shows on any picture
        layer.paste(self._strip(strip), box[:2])
        d.rectangle((box[0] - stroke, box[1] - stroke, box[2] + stroke - 1, box[3] + stroke - 1), outline=th.text + (255,), width=max(1, stroke // 2))
        if self._labels:
            font = ctx.fonts.load_role("sans_bold", max(30, round(30 * k)))
            y = box[3] + 2 * stroke + round(6 * k)
            for text, x, anchor in ((self._labels[0], box[0], "lt"), (self._labels[1], box[2], "rt")):
                d.text((x, y), text, font=font, fill=th.text + (255,), stroke_width=stroke, stroke_fill=th.stroke + (255,), anchor=anchor)
        return layer

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        return ctx.text.ink_bounds(self._base(size, ctx))

    def _mark(self, sub: Image.Image, origin: tuple[int, int], size: tuple[int, int], t: float, ctx: Ctx) -> None:
        """The gold window over the strip, drawn on a copy of the base's bounding patch."""
        k, strip = self._geometry(size, ctx)
        a, b = self.window(t)
        ya, yb = self._rows(t, size)
        x0, x1 = strip.x0 + a * strip.width, strip.x0 + b * strip.width
        y0, y1 = strip.y0 + ya * strip.height, strip.y0 + max(yb, ya) * strip.height
        stroke, gold = max(1, round(3 * k)), ctx.theme.accent
        rx0, ry0 = round(x0) - origin[0], round(y0) - origin[1]
        rx1, ry1 = max(round(x1) - 1 - origin[0], rx0), max(round(y1) - 1 - origin[1], ry0)
        mx0, my0 = max(0, rx0 - 2 * stroke - 2), max(0, ry0 - 2 * stroke - 2)
        mx1, my1 = min(sub.width, rx1 + 2 * stroke + 3), min(sub.height, ry1 + 2 * stroke + 3)
        if mx1 <= mx0 or my1 <= my0:
            return
        marker = Image.new("RGBA", (mx1 - mx0, my1 - my0), (0, 0, 0, 0))
        d = ImageDraw.Draw(marker)
        rect = (rx0 - mx0, ry0 - my0, rx1 - mx0, ry1 - my0)
        d.rectangle(rect, fill=gold + (70,))
        d.rectangle((rect[0] - stroke, rect[1] - stroke, rect[2] + stroke, rect[3] + stroke), outline=ctx.theme.stroke + (255,), width=stroke)
        d.rectangle(rect, outline=gold + (255,), width=stroke)
        sub.alpha_composite(marker, (mx0, my0))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        base = self._base(canvas.size, ctx)
        if isinstance(base, ImagePatch):
            if base.empty:
                return
            sub = base.image.copy()
            xy = base.position
        else:
            b = base.getbbox()
            if not b:
                return
            sub = base.crop(b)
            xy = b[:2]
        self._mark(sub, xy, canvas.size, t, ctx)
        canvas.composite(ImagePatch(sub, xy, False, None, canvas.size), a)

    def clear_cache(self) -> None:
        """Clears transient mini map ink and work caches (PRB-5, EPIC-016F)."""
        self._cache.clear()
        self._work.clear()
