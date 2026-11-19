"""FX-16: one picture above and a grid of detail cells below that fill in as the voice reaches each detail."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Crop, Ctx, ImageSampler, Picture, Span, TextStyle, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from ..models.grid_cell import GridCell
from .drawing import check_box, check_positive, ease

__all__ = ["DetailGrid"]


class DetailGrid(Overlay):
    """The top `split` of the frame shows `focus_a` of `picture_a` (pushing in slowly); the rest is a grid of `columns` columns with one cell for each of `cells` (a `GridCell`: box in picture pixels, label, second, and the room
    around the box), in reading order. A cell is empty until its second, then fades in over `slide` seconds showing its box of `picture_b` with its label in a band at the bottom of the
    cell (clear of the subtitles, which sit over the lower middle of the frame) and stays to the end. The slow push of the top picture counts from `since` (the span's start when left out), so a grid that follows an FX-06 picks up the push where it stopped.
    It paints the whole frame, so it is the bottom layer, like FX-06.

    >>> DetailGrid(None, (0, 0, 10, 10), None, [GridCell((0, 0, 5, 5), "A", 1.0)], None, "A | B", (0.0, 4.0)).fx_id
    'FX-16'
    """
    fx_id, title = "FX-16", "Detail grid"
    kind, text = LayerKind.IMAGE, ""

    def __init__(self, picture_a: Picture, focus_a: tuple[float, float, float, float], picture_b: Picture, cells: Sequence[GridCell], sampler: ImageSampler, source: str,
                 span: Span | tuple[float, float], columns: int = 2, split: float = 0.5, slide: float = 0.4, push: float = 0.05, margin: float = 1.7, since: float | None = None) -> None:
        check_box(focus_a, "FX-16")
        check_positive(slide, "slide", "FX-16")
        if not cells or columns < 1 or not 0.1 <= split <= 0.9:
            raise VidkitError(f"FX-16 needs at least one cell, a column count of 1 or more and a split between 0.1 and 0.9, got {len(cells)} cells, {columns} columns, split {split}",
                              fix="write at least one cell; `columns` 2 and `split` 0.5 are usual")
        self._pa, self._pb, self._fa, self._cells, self._sampler, self._source = picture_a, picture_b, focus_a, tuple(cells), sampler, source
        self._span, self._columns, self._split, self._slide, self._push, self._margin = Span.from_value(span), columns, split, slide, push, margin
        self._since = self._span.start if since is None else since

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    def amount(self, t: float) -> float:
        return 1.0 if self._span[0] <= t < self._span[1] else 0.0

    def appear(self, i: int, t: float) -> float:
        """How much of cell `i` shows at scene time `t`: 0 before its second (a scene second, whatever the span starts at), 1 once it has faded in."""
        return ease((t - self._cells[i].at) / self._slide)

    def rect(self, i: int, size: tuple[int, int]) -> tuple[int, int, int, int]:
        """`(x0, y0, x1, y1)` of cell `i` in a frame of `size`."""
        w, h = size
        top, rows = round(h * self._split), -(-len(self._cells) // self._columns)
        cw, ch = w // self._columns, (h - top) // rows
        x, y = (i % self._columns) * cw, top + (i // self._columns) * ch
        return x, y, x + cw, y + ch

    def _crop(self, box: tuple[float, float, float, float], size: tuple[int, int], margin: float, zoom: float = 1.0) -> Crop:
        width = max(box[2] - box[0], (box[3] - box[1]) * size[0] / size[1]) * margin / zoom
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        return Crop(cx - width / 2, cy - width * size[1] / size[0] / 2, width)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        top, k = round(h * self._split), w / ctx.theme.reference_width
        canvas.fill(ctx.theme.background)
        zoom = 1 + self._push * (t - self._since)
        canvas.paste(self._sampler.sample(self._pa, self._crop(self._fa, (w, top), self._margin, zoom), (w, top)), (0, 0))
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        for i in range(len(self._cells)):
            a = self.appear(i, t)
            if a > 0:
                self._cell(layer, ctx, i, a, k)
        draw, line = ImageDraw.Draw(layer), max(1, round(3 * k))
        draw.rectangle((0, top - line, w, top + line), fill=ctx.theme.accent + (255,))
        for i in range(len(self._cells)):
            draw.rectangle(self.rect(i, canvas.size), outline=ctx.theme.accent + (255,), width=line)
        canvas.composite(layer)

    def _cell(self, layer: Image.Image, ctx: Ctx, i: int, a: float, k: float) -> None:
        cell = self._cells[i]
        x0, y0, x1, y1 = self.rect(i, layer.size)
        size = (x1 - x0, y1 - y0)
        sampled = self._sampler.sample(self._pb, self._crop(cell.box, size, cell.margin or self._margin), size)
        tile = sampled.image.convert("RGBA") if hasattr(sampled, "image") else sampled.convert("RGBA")
        band, font = max(20, round(44 * k)), ctx.fonts.load(max(8, round(26 * k)), bold=True)
        ImageDraw.Draw(tile).rectangle((0, size[1] - band, size[0], size[1]), fill=ctx.theme.background + (235,))
        text = ctx.text.render(size, cell.label, font, (size[0] / 2, size[1] - band / 2), TextStyle(ctx.theme.accent, 255, ctx.theme.stroke, max(1, round(2 * k))))
        text.composite_onto(tile)
        tile.putalpha(tile.getchannel("A").point(lambda v: round(v * a)))
        layer.alpha_composite(tile, (x0, y0))

    def clear_cache(self) -> None:
        """Clears transient sampler cache (PRB-5, EPIC-016F)."""
        self._sampler.clear_cache()
