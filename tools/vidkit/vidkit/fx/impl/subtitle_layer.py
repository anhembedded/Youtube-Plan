"""FX-14: the spoken words at the bottom of the frame."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

from PIL import Image

from vidkit.core import Canvas, Ctx, Rect, Span, TextShadow, TextStyle
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import fade
from .ink_cache import cached_layer

__all__ = ["SubtitleLayer"]


class SubtitleLayer(Overlay):
    """Shows each cue (`(start, end, text)` in the scene's own seconds) wrapped to the width of the safe zone and sitting on the subtitle band: the last line
    ends at `bottom` (a fraction of the frame height). A cue fades in and out over `edge` seconds. `size` is for the theme's reference frame.

    >>> SubtitleLayer([(0.0, 1.0, "Hello")], (0.0, 2.0)).fx_id
    'FX-14'
    """
    fx_id, title = "FX-14", "Subtitles"
    kind, source = LayerKind.TEXT, ""
    glyph_only = True

    # Defaults of the old build (`render_lib.py`) for the 1080 x 1920 frame of the AMN-8 channel (CH-9 safe zone): text size 48 px at the reference frame, the last line
    # ending at 84 % of the height, fades of 0.12 s. With `highlight` the word being said is drawn again in the accent colour (VK-24). A video that needs other values passes them (D-076).
    def __init__(self, cues: Sequence[tuple[float, float, str]], span: Span | tuple[float, float], size: int = 48, bottom: float = 0.84, edge: float = 0.12,
                 highlight: bool = False) -> None:
        self._cache: OrderedDict = OrderedDict()
        self._word_cache: OrderedDict = OrderedDict()
        self._cues, self._span, self._size, self._bottom, self._edge, self._highlight = tuple(cues), Span.from_value(span), size, bottom, edge, highlight

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return " ".join(c[2] for c in self._cues)

    @property
    def moving(self) -> bool:
        return False  # words appearing are not picture motion: a still picture under subtitles is still (VK-15)

    def amount(self, t: float) -> float:
        return max((fade(t, s, e, min(self._edge, (e - s) / 2)) for s, e, _ in self._cues), default=0.0)

    def _current(self, t: float) -> str | None:
        return next((text for s, e, text in self._cues if s <= t < e), None)

    def current(self, t: float) -> str | None:
        """The text of the cue shown at second `t` of the scene, or `None` when none is.

        >>> SubtitleLayer([(0.0, 1.0, "Hello")], (0.0, 2.0)).current(0.5)
        'Hello'
        """
        return self._current(t)

    def _lines(self, text: str, size: tuple[int, int], ctx: Ctx):
        k = size[0] / ctx.theme.reference_width
        font = ctx.fonts.load(max(8, round(self._size * k)), bold=False)
        left, right = ctx.theme.safe_left * k, ctx.theme.safe_right * k
        return font, ctx.text.wrap(text, font, right - left)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        text = self._current(t)
        return None if text is None else ctx.text.ink_bounds(self._render(text, size, ctx, 1.0))

    @property
    def static_spans(self) -> tuple[Span, ...]:
        if self._highlight:
            return ()
        ordered = sorted((s, e) for s, e, _ in self._cues)
        if any(ordered[i + 1][0] < ordered[i][1] for i in range(len(ordered) - 1)):
            return ()
        spans = []
        for s, e in ordered:
            edge = min(self._edge, (e - s) / 2)
            a, b = max(self._span.start, s + edge), min(self._span.end, e - edge)
            if a < b:
                spans.append(Span(a, b))
        return tuple(spans)

    def _render(self, text: str, size: tuple[int, int], ctx: Ctx, amount: float):
        """A cue is drawn once per size, context and fade amount (full amount for most of its time), then reused (EPIC-014A)."""
        return cached_layer(self._cache, (text, size, amount), (ctx.theme, ctx.fonts, ctx.text), lambda: self._draw(text, size, ctx, amount), 12)

    def _draw(self, text: str, size: tuple[int, int], ctx: Ctx, amount: float):
        font, lines = self._lines(text, size, ctx)
        k, w, h = size[0] / ctx.theme.reference_width, *size
        pitch = font.size * 1.3
        centre_y = h * self._bottom - pitch * len(lines) / 2
        style = TextStyle(ctx.theme.subtitle_text, round(255 * amount), ctx.theme.subtitle_stroke, max(1, round(2 * k)), TextShadow((0, 0, 0), round(200 * amount), 5 * k, round(6 * k), round(2 * k), round(3 * k)))
        return ctx.text.render_lines(size, lines, font, (w / 2, centre_y), style, 1.3)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        text, a = self._current(t), self.amount(t)
        if text is not None and a > 0:
            canvas.composite(self._render(text, canvas.size, ctx, a))
            if self._highlight:
                canvas.composite(self._word(t, text, canvas.size, ctx, a))

    def spoken_word(self, t: float) -> int | None:
        """The number (from 0) of the word being said at `t` in the cue shown then: the cue's seconds are shared out by the characters of its words, each with the space
        after it (the method of the captions, no speech recognition, D-082). `None` between cues.

        >>> SubtitleLayer([(0.0, 4.0, "aa bbbbbb cc")], (0.0, 5.0)).spoken_word(0.5)
        0
        """
        cue = next(((s, e, text) for s, e, text in self._cues if s <= t < e), None)
        if cue is None:
            return None
        s, e, text = cue
        weights = [len(w) + 1 for w in text.split()]
        if not weights or e <= s:
            return None
        done, total = 0.0, float(sum(weights))
        for i, weight in enumerate(weights):
            done += weight
            if (t - s) / (e - s) < done / total:
                return i
        return len(weights) - 1

    def _word(self, t: float, text: str, size: tuple[int, int], ctx: Ctx, amount: float):
        """The spoken word again, in the accent colour, exactly over its place in the subtitle."""
        index = self.spoken_word(t)
        if index is None:
            return Image.new("RGBA", size, (0, 0, 0, 0))
        return cached_layer(self._word_cache, ("word", text, index, size, amount), (ctx.theme, ctx.fonts, ctx.text),
                            lambda: self._draw_word(index, text, size, ctx, amount), 2)

    def _draw_word(self, index: int, text: str, size: tuple[int, int], ctx: Ctx, amount: float):
        font, lines = self._lines(text, size, ctx)
        k, w, h = size[0] / ctx.theme.reference_width, *size
        pitch = font.size * 1.3
        seen = 0
        for j, line in enumerate(lines):
            words = line.split()
            if index < seen + len(words):
                before = words[:index - seen]
                width = ctx.text.measure([" ".join(before + [words[index - seen]])], font)[0]
                own = ctx.text.measure([words[index - seen]], font)[0]
                x = w / 2 - ctx.text.measure([line], font)[0] / 2 + width - own / 2
                y = h * self._bottom - pitch * len(lines) / 2 + (j - (len(lines) - 1) / 2) * pitch
                style = TextStyle(ctx.theme.accent, round(255 * amount), ctx.theme.stroke, max(1, round(2 * k)))
                return ctx.text.render(size, words[index - seen], font, (x, y), style)
            seen += len(words)
        return Image.new("RGBA", size, (0, 0, 0, 0))

    def clear_cache(self) -> None:
        """Clears transient rendered subtitle ink cache (PRB-5, EPIC-016F)."""
        self._cache.clear()
        self._word_cache.clear()
