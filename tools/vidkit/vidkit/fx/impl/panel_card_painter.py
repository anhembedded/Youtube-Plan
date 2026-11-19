"""A rounded translucent panel with lines of different roles."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, ImagePatch, Rect, TextStyle

from ..contracts.card_painter import CardPainter
from ..models.card_line import CardLine
from .card_runs import row_runs
from .drawing import ease, panel

__all__ = ["PanelCardPainter"]

RULE_GAP = 0.42     # a divider takes this share of the text size above and below its line


class PanelCardPainter(CardPainter):
    """Panel in the theme's background and accent colours; each line in the role it names (a plain string is a `strong` line) and a divider for a `rule`; the panel slides up
    over the first `slide` seconds.

    >>> PanelCardPainter().paint.__name__
    'paint'
    """

    # role: (size relative to the card's text size, bold, accent colour). The plain line is `strong`: bold, the text colour, the card size.
    ROLES = {"title": (1.12, True, True), "strong": (1.0, True, False), "body": (0.86, False, False), "accent": (0.8, False, True)}

    def __init__(self, slide: float = 0.45) -> None:
        self._slide = slide
        self._cache: OrderedDict = OrderedDict()

    @property
    def slide_seconds(self) -> float:
        return self._slide

    @property
    def supports_pulse(self) -> bool:
        return True

    def clear_cache(self) -> None:
        self._cache.clear()

    @staticmethod
    def _as_lines(lines: Sequence[str | CardLine]) -> list[CardLine]:
        return [x if isinstance(x, CardLine) else CardLine(str(x)) for x in lines]

    def _rows(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], size: int) -> list[tuple]:
        """Each row as (role, text, font, height, width, opacity, runs): the lines wrapped inside 74 % of the frame width, a divider as one row with no text;
        `runs` are the emphasised and plain character ranges of the row (empty when the line has no emphasis)."""
        w = frame_size[0]
        k = w / ctx.theme.reference_width
        rows = []
        for line in self._as_lines(lines):
            if line.style == "rule":
                rows.append(("rule", "", None, size * k * RULE_GAP * 2, 0.0, 1.0, ()))
                continue
            scale, bold, _ = self.ROLES[line.style]
            font = ctx.fonts.load(max(8, round(size * scale * k)), bold=bold)
            wrapped = ctx.text.wrap(line.text, font, w * 0.74, balance=False)
            runs = row_runs(line.text, wrapped, line.marks)
            for text, run in zip(wrapped, runs):
                rows.append((line.style, text, font, font.size * 1.25, ctx.text.measure([text], font)[0], line.opacity, run))
        return rows

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int):
        """The rows, the panel box and the top of the first row."""
        w, h = frame_size
        k = w / ctx.theme.reference_width
        rows = self._rows(frame_size, ctx, lines, size)
        tw, th = max((r[4] for r in rows), default=0.0), sum(r[3] for r in rows)
        pad = 44 * k
        cy = h * y + (1 - ease(progress / self._slide)) * 60 * k
        box = (w / 2 - tw / 2 - pad, cy - th / 2 - pad, w / 2 + tw / 2 + pad, cy + th / 2 + pad)
        return rows, box, cy - th / 2

    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int) -> Rect:
        return Rect(*self._layout(frame_size, ctx, lines, progress, y, size)[1])

    def _ring(self, canvas: Canvas, ctx: Ctx, box, progress: float, amount: float, pulse: float, k: float) -> None:
        phase = progress % pulse / pulse
        grow = 40 * phase * k
        stroke_w = max(2, round(3 * k))
        pad = math.ceil(grow) + stroke_w + 4
        w, h = canvas.size
        px0, py0 = max(0, math.floor(box[0]) - pad), max(0, math.floor(box[1]) - pad)
        px1, py1 = min(w, math.ceil(box[2]) + pad), min(h, math.ceil(box[3]) + pad)
        if px1 <= px0 or py1 <= py0:
            return
        ring = Image.new("RGBA", (px1 - px0, py1 - py0), (0, 0, 0, 0))
        ImageDraw.Draw(ring).rounded_rectangle(
            (box[0] - grow - px0, box[1] - grow - py0, box[2] + grow - px0, box[3] + grow - py0),
            radius=28 * k + grow,
            outline=ctx.theme.accent + (round(200 * amount * (1 - phase)),),
            width=stroke_w,
        )
        canvas.composite(ImagePatch(ring, (px0, py0), False, None, canvas.size))

    def _rule_patch(self, frame_size: tuple[int, int], ctx: Ctx, box, top: float, amount: float, k: float) -> ImagePatch:
        pad = 30 * k
        stroke_w = max(1, round(2 * k))
        w, h = frame_size
        px0, py0 = max(0, math.floor(box[0] + pad) - stroke_w - 2), max(0, math.floor(top) - stroke_w - 2)
        px1, py1 = min(w, math.ceil(box[2] - pad) + stroke_w + 2), min(h, math.ceil(top) + stroke_w + 2)
        if px1 <= px0 or py1 <= py0:
            return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, frame_size)
        layer = Image.new("RGBA", (px1 - px0, py1 - py0), (0, 0, 0, 0))
        ImageDraw.Draw(layer).line((box[0] + pad - px0, top - py0, box[2] - pad - px0, top - py0),
                                   fill=ctx.theme.accent + (round(150 * amount),), width=stroke_w)
        return ImagePatch(layer, (px0, py0), False, None, frame_size)

    def _row_patches(self, ctx: Ctx, frame_size: tuple[int, int], row: tuple, cy: float, amount: float, k: float) -> list[ImagePatch]:
        """The text of one row: a single patch, or one patch per run when the row has an emphasised phrase (that run in the accent colour at full opacity)."""
        role, text, font, _, width, opacity, runs = row
        w = frame_size[0]
        base = ctx.theme.accent if self.ROLES[role][2] else ctx.theme.text
        stroke = max(1, round(2 * k))

        def style(colour, op):
            return TextStyle(colour, round(255 * amount * op), ctx.theme.stroke, stroke)
        if not runs:
            return [ctx.text.render_lines(frame_size, [text], font, (w / 2, cy), style(base, opacity), 1.25)]
        left, out = w / 2 - width / 2, []
        for s, e, hot in runs:
            seg = text[s:e]
            s += len(seg) - len(seg.lstrip())
            e -= len(seg) - len(seg.rstrip())
            if e > s:
                cx = left + (font.getlength(text[:s]) + font.getlength(text[:e])) / 2
                out.append(ctx.text.render_lines(frame_size, [text[s:e]], font, (cx, cy), style(ctx.theme.accent if hot else base, 1.0 if hot else opacity), 1.25))
        return out

    def _build_static(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], y: float, size: int):
        w, _ = frame_size
        k = w / ctx.theme.reference_width
        rows, box, top = self._layout(frame_size, ctx, lines, self._slide, y, size)
        panel_patch = panel(frame_size, box, ctx.theme.background, ctx.theme.accent, 1.0, 28 * k, max(2, 4 * k), glow=10 * k)
        items = []
        for row in rows:
            height = row[3]
            if row[0] == "rule":
                items.append(self._rule_patch(frame_size, ctx, box, top + height / 2, 1.0, k))
            else:
                items.extend(self._row_patches(ctx, frame_size, row, top + height / 2, 1.0, k))
            top += height
        return panel_patch, tuple(items), box

    def _cached_static(self, key, deps: tuple, make):
        hit = self._cache.get(key)
        if hit is not None and len(hit[0]) == len(deps) and all(a is b or a == b for a, b in zip(hit[0], deps)):
            self._cache.move_to_end(key)
            return hit[1]
        val = make()
        self._cache[key] = (deps, val)
        while len(self._cache) > 8:
            self._cache.popitem(last=False)
        return val

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        w, _ = canvas.size
        k = w / ctx.theme.reference_width
        if progress >= self._slide and amount >= 1.0:
            key = (canvas.size, tuple(self._as_lines(lines)), y, size)
            panel_patch, items, box = self._cached_static(key, (ctx.theme, ctx.fonts, ctx.text),
                                                          lambda: self._build_static(canvas.size, ctx, lines, y, size))
            canvas.composite(panel_patch)
            if pulse:
                self._ring(canvas, ctx, box, progress, amount, pulse, k)
            for item in items:
                canvas.composite(item)
            return
        rows, box, top = self._layout(canvas.size, ctx, lines, progress, y, size)
        canvas.composite(panel(canvas.size, box, ctx.theme.background, ctx.theme.accent, amount, 28 * k, max(2, 4 * k), glow=10 * k))
        if pulse:
            self._ring(canvas, ctx, box, progress, amount, pulse, k)
        for row in rows:
            height = row[3]
            if row[0] == "rule":
                canvas.composite(self._rule_patch(canvas.size, ctx, box, top + height / 2, amount, k))
            else:
                for patch in self._row_patches(ctx, canvas.size, row, top + height / 2, amount, k):
                    canvas.composite(patch)
            top += height
