"""FX-28: a grid of N cells of which M light up one after another (VK-81)."""
from __future__ import annotations

import math
from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Colour, Ctx, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import ease, fade

__all__ = ["CellGrid"]


class CellGrid(Overlay):
    """`total` square cells in rows inside `box` (fractions of the frame), each an outline; the `lit` ones (a count, spread evenly, or the cell numbers from 0) fill with the accent
    colour one after another from `first` every `step` seconds. A graphic of a count (59 reports, 6 used): where the lit cells sit carries no meaning.

    >>> CellGrid((0.0, 5.0), total=59, lit=6).fx_id
    'FX-28'
    """
    fx_id, title = "FX-28", "Cell grid"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, span: Span | tuple[float, float], total: int = 59, lit: int | Sequence[int] = 6, first: float = 1.0, step: float = 0.7,
                 box: tuple[float, float, float, float] = (0.1, 0.16, 0.9, 0.74), colour: Colour | None = None, gap: float = 0.22, grow: float = 0.3,
                 edge: float = 0.5) -> None:
        if total < 1:
            raise VidkitError(f"FX-28 `total` is {total}", fix="use at least one cell")
        if not step > 0 or not 0 <= gap < 1 or len(box) != 4 or not (0.0 <= box[0] < box[2] <= 1.0 and 0.0 <= box[1] < box[3] <= 1.0):
            raise VidkitError(f"FX-28 `step` is {step}, `gap` {gap}, `box` {tuple(box)}",
                              fix="use a step above 0, gap from 0 to less than 1, and a box (x0, y0, x1, y1) inside the frame")
        if not grow >= 0:
            raise VidkitError(f"FX-28 `grow` is {grow}", fix="use zero for an immediate fill or a positive duration in seconds")
        self._total, self._first, self._step, self._box, self._colour = int(total), float(first), float(step), tuple(box), colour
        self._gap, self._grow, self._edge, self._span = float(gap), float(grow), edge, Span.from_value(span)
        self._lit = self._lit_cells(lit)

    def _lit_cells(self, lit: int | Sequence[int]) -> tuple[int, ...]:
        if isinstance(lit, int):
            if not 0 <= lit <= self._total:
                raise VidkitError(f"FX-28 lights {lit} of {self._total} cells", fix="use a `lit` count from 0 to `total`")
            return tuple(round((i + 0.5) * self._total / lit - 0.5) for i in range(lit))
        cells = tuple(int(i) for i in lit)
        if any(not 0 <= i < self._total for i in cells) or len(set(cells)) != len(cells):
            raise VidkitError(f"FX-28 `lit` {cells} names a cell outside 0..{self._total - 1} or twice", fix="name each lit cell once, counting from 0")
        return cells

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def lit_indexes(self) -> tuple[int, ...]:
        """The numbers of the lit cells, in the order they light."""
        return self._lit

    def lit_count(self, t: float) -> int:
        """How many cells have started to light at scene second `t`."""
        return sum(1 for n in range(len(self._lit)) if t >= self._first + n * self._step)

    def cell_boxes(self, size: tuple[int, int]) -> list[tuple[float, float, float, float]]:
        """The pixel box of each cell on a frame of `size`: the largest squares that hold `total` cells inside the box, centred in it."""
        w, h = size
        bw, bh = (self._box[2] - self._box[0]) * w, (self._box[3] - self._box[1]) * h
        cols = max(range(1, self._total + 1), key=lambda c: (min(bw / c, bh / math.ceil(self._total / c)), -c))
        rows = math.ceil(self._total / cols)
        pitch = min(bw / cols, bh / rows)
        x0, y0 = self._box[0] * w + (bw - cols * pitch) / 2, self._box[1] * h + (bh - rows * pitch) / 2
        pad = pitch * self._gap / 2
        return [(x0 + (i % cols) * pitch + pad, y0 + (i // cols) * pitch + pad, x0 + (i % cols + 1) * pitch - pad, y0 + (i // cols + 1) * pitch - pad) for i in range(self._total)]

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        k, col = canvas.size[0] / ctx.theme.reference_width, self._colour or ctx.theme.accent
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        draw, order, line = ImageDraw.Draw(layer), {cell: n for n, cell in enumerate(self._lit)}, max(1, round(3 * k))
        for i, box in enumerate(self.cell_boxes(canvas.size)):
            u = self._fill_amount(t - self._first - order[i] * self._step) if i in order else 0.0
            draw.rectangle(box, fill=col + (round(255 * a * u),), outline=ctx.theme.text + (round(90 * a * (1 - u)),) if u < 1 else col + (round(255 * a),), width=line)
        canvas.composite(layer)

    def _fill_amount(self, elapsed: float) -> float:
        return ease(elapsed / self._grow) if self._grow else float(elapsed >= 0)
