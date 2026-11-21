"""FX-06: two pictures one above the other, or side by side, each focused on its own detail."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Affine, Canvas, Crop, Ctx, ImageSampler, Picture, PillowCanvas, Span, TextStyle, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from ..models.highlight_mark import HighlightMark
from .document_highlight import draw_mark
from .drawing import check_box, check_positive, ease

__all__ = ["SplitCompare"]


class SplitCompare(Overlay):
    """The top half shows `focus_a` of `picture_a`, the bottom half `focus_b` of `picture_b` (boxes in picture pixels); each half shows its box with `margin` times
    its size around it (so the detail is not cut), slides in from its own side over `slide` seconds and pushes in slowly. It paints the whole frame, so it is
    the bottom layer; the source line names both pictures.

    With `real_widths` (the width of each box in centimetres) both halves are drawn at **one scale**: the same number of frame pixels per centimetre, so the
    larger object looks larger; `margin` then applies to the larger one. With `labels` a measuring line with that label is drawn once: under the upper object and over the lower one, so both face the divider and stay clear of the subtitles; however far the push grows the objects,
    each line and label stays on its own side of the divider, at least `label_gap` (120) reference pixels from it (0 sets the labels from the boxes alone, the first look). `reveal_under` (False brings back the grey background painted before the slide). `fade_out` (seconds, 0) melts the split into the layer under it over the last seconds of its span. The measuring lines are drawn once the halves are in place. While the halves slide in, the effect does not paint
    the background, so the layer under it shows where they have not reached yet.

    `layout` ("rows", the default) stacks the pictures; "columns" puts `picture_a` in the left half and `picture_b` in the right half with a vertical divider (each half slides in from its own side, and `labels`
    and their measuring lines are drawn above the objects, inside their own half). `marks` is a list of `(on, HighlightMark)`: an FX-24 underline, highlight or box over a detail of picture `on` (0 or 1, in picture
    pixels and scene seconds), drawn once the halves are in place and clipped to its half, so a detail can be pointed out inside the split.

    >>> SplitCompare(None, None, (0, 0, 10, 10), (0, 0, 10, 10), None, "A | B", (0.0, 2.0)).fx_id
    'FX-06'
    """
    fx_id, title = "FX-06", "Split compare"
    kind, text = LayerKind.IMAGE, ""

    def __init__(self, picture_a: Picture, picture_b: Picture, focus_a: tuple[float, float, float, float], focus_b: tuple[float, float, float, float],
                 sampler: ImageSampler, source: str, span: Span | tuple[float, float], slide: float = 0.6, push: float = 0.05, margin: float = 1.7,
                 real_widths: tuple[float, float] | None = None, labels: tuple[str, str] | None = None, label_gap: float = 120.0, reveal_under: bool = True, fade_out: float = 0.0,
                 layout: str = "rows", marks: Sequence[tuple[int, HighlightMark]] = (), sources: tuple[str, ...] = ()) -> None:
        check_box(focus_a, "FX-06")
        check_box(focus_b, "FX-06")
        check_positive(slide, "slide", "FX-06")
        for given, what in ((real_widths, "real_widths"), (labels, "labels")):
            if given is not None and len(given) != 2:
                raise VidkitError(f"FX-06 `{what}` needs exactly two values (upper, lower), got {len(given)}", fix=f"write two values for `{what}`")
        if layout not in ("rows", "columns"):
            raise VidkitError(f"FX-06 `layout` is {layout!r}", fix='write "rows" (one above the other) or "columns" (side by side)')
        for on, _ in marks:
            if on not in (0, 1):
                raise VidkitError(f"an FX-06 mark is `on` {on!r}", fix="write 0 for the first picture or 1 for the second")
        self._layout, self._marks = layout, tuple(marks)
        self._sources = tuple(sources)
        if real_widths is not None:
            for width in real_widths:
                check_positive(width, "real width", "FX-06")
        self._pa, self._pb, self._fa, self._fb, self._sampler = picture_a, picture_b, focus_a, focus_b, sampler
        self._source, self._span, self._slide, self._push, self._margin = source, Span.from_value(span), slide, push, margin
        self._real, self._labels, self._gap, self._reveal, self._fade_out = real_widths, labels, label_gap, reveal_under, max(0.0, fade_out)

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def source_parts(self) -> tuple[str, ...]:
        return self._sources

    def amount(self, t: float) -> float:
        return 1.0 if self._span[0] <= t < self._span[1] else 0.0

    def crop(self, which: int, size: tuple[int, int], t: float) -> Crop:
        """The part of picture `which` (0 first, 1 second) shown in a half of `size` at `t`."""
        x0, y0, x1, y1 = (self._fa, self._fb)[which]
        zoom = 1 + self._push * (t - self._span[0])
        if self._real is None:
            width = max(x1 - x0, (y1 - y0) * size[0] / size[1]) * self._margin / zoom
        else:
            width = (x1 - x0) / self._real[which] * max(self._real) * self._margin / zoom
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        return Crop(cx - width / 2, cy - width * size[1] / size[0] / 2, width)

    def pixels_per_cm(self, t: float, size: tuple[int, int]) -> tuple[float, float] | None:
        """Frame pixels per centimetre in each half at `t` (equal in the two halves), or None when no real widths were given."""
        if self._real is None:
            return None
        cells = self._cells(size)[0]
        return tuple(cells[i][0] / self.crop(i, cells[i], t).width * (f[2] - f[0]) / self._real[i] for i, f in enumerate((self._fa, self._fb)))

    def _cells(self, size: tuple[int, int]) -> tuple[tuple[tuple[int, int], tuple[int, int]], tuple[tuple[int, int], tuple[int, int]]]:
        """The sizes and the top left corners of the two halves on a frame of `size`: one above the other, or side by side."""
        w, h = size
        if self._layout == "columns":
            return ((w // 2, h), (w - w // 2, h)), ((0, 0), (w // 2, 0))
        return ((w, h // 2), (w, h - h // 2)), ((0, 0), (0, h // 2))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        left = self._span[1] - t
        if self._fade_out > 0 and left < self._fade_out:       # the last `fade_out` seconds: the split melts into what lies under it
            own = PillowCanvas(canvas.size, ctx.theme.background)
            self._paint(own, t, ctx)
            canvas.composite(own.image, ease(max(0.0, left) / self._fade_out))
        else:
            self._paint(canvas, t, ctx)

    def _paint(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        move = 1 - ease((t - self._span[0]) / self._slide)
        sizes, origins = self._cells(canvas.size)
        if move <= 0 or not self._reveal:      # while the halves slide in, what is under the effect shows where they have not reached yet (no empty grey frame, video 06); `reveal_under=False` brings the first look back
            canvas.fill(ctx.theme.background)
        for i, picture in enumerate((self._pa, self._pb)):
            shift = round((-sizes[i][0] if i == 0 else sizes[i][0]) * move)
            canvas.paste(self._sampler.sample(picture, self.crop(i, sizes[i], t), sizes[i]), (origins[i][0] + shift, origins[i][1]))
        line = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        thick = max(1, round(3 * k))
        divider = (origins[1][0] - thick, 0, origins[1][0] + thick, h) if self._layout == "columns" else (0, origins[1][1] - thick, w, origins[1][1] + thick)
        ImageDraw.Draw(line).rectangle(divider, fill=ctx.theme.accent + (255,))
        canvas.composite(line)
        if move <= 0:
            if self._labels:
                self._brackets(canvas, ctx, t, sizes, origins, k)
            self._paint_marks(canvas, ctx, t, sizes, origins, k)

    @staticmethod
    def _clip(layer: Image.Image, size: tuple[int, int], origin: tuple[int, int]) -> Image.Image:
        """`layer` with everything outside the half at `origin` of `size` made clear."""
        out, box = Image.new("RGBA", layer.size, (0, 0, 0, 0)), (origin[0], origin[1], origin[0] + size[0], origin[1] + size[1])
        out.paste(layer.crop(box), box[:2])
        return out

    def _paint_marks(self, canvas: Canvas, ctx: Ctx, t: float, sizes, origins, k: float) -> None:
        """The FX-24 marks, each drawn in the picture space of its half and clipped to it."""
        for on, mark in self._marks:
            if t < mark.start or (mark.until is not None and t >= mark.until):
                continue
            crop = self.crop(on, sizes[on], t)
            layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            to_frame = Affine.translate(-crop.left, -crop.top).then(Affine.scale(sizes[on][0] / crop.width)).then(Affine.translate(*origins[on]))      # picture pixels to frame pixels of this half
            draw_mark(ImageDraw.Draw(layer), mark, to_frame, t, 1.0, k, ctx.theme.accent)
            canvas.composite(self._clip(layer, sizes[on], origins[on]))

    def _brackets(self, canvas: Canvas, ctx: Ctx, t: float, sizes, origins, k: float) -> None:
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        draw, colour, cap, thick = ImageDraw.Draw(layer), ctx.theme.accent + (255,), 20 * k, max(2, round(5 * k))
        font = ctx.fonts.load(max(8, round(40 * k)), bold=True)
        columns, half = self._layout == "columns", canvas.size[1] // 2
        for i, (x0, y0, x1, y1) in enumerate((self._fa, self._fb)):
            crop = self.crop(i, sizes[i], t)
            scale = sizes[i][0] / crop.width
            left, right = origins[i][0] + (x0 - crop.left) * scale, origins[i][0] + (x1 - crop.left) * scale
            over = columns or i == 1          # rows: the lower object has its line over it and the upper one under it, both facing the divider; columns: both lines are over their objects, away from the subtitles
            y = origins[i][1] + ((y0 if over else y1) - crop.top) * scale + (-36 if over else 36) * k
            if self._gap > 0 and not columns:
                y = max(y, half + self._gap * k) if over else min(y, half - self._gap * k)       # the push grows the objects toward the divider: keep each label on its own side of it (video 06)
            draw.line([(left, y), (right, y)], fill=colour, width=thick)
            for x in (left, right):
                draw.line([(x, y - cap), (x, y + cap)], fill=colour, width=thick)
            style = TextStyle(ctx.theme.accent, 255, ctx.theme.stroke, max(2, round(4 * k)))
            patch = ctx.text.render(canvas.size, self._labels[i], font, ((left + right) / 2, y + (-48 if over else 48) * k), style)
            patch.composite_onto(layer)
        canvas.composite(self._cut(layer, sizes, origins) if columns else layer)

    def _cut(self, layer: Image.Image, sizes, origins) -> Image.Image:
        """`layer` cut to the two halves, so nothing crosses the divider."""
        a = self._clip(layer, sizes[0], origins[0])
        a.alpha_composite(self._clip(layer, sizes[1], origins[1]))
        return a

    def clear_cache(self) -> None:
        """Clears transient sampler cache (PRB-5, EPIC-016F)."""
        self._sampler.clear_cache()

