"""Named text animations (`typewriter`, `word_pop`, `line_rise`) without Node.js (VK-118)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Rect, Span, TextStyle, VidkitError
from vidkit.scene import Layer, LayerKind

from ..contracts.text_animator import TextAnimator

__all__ = ["AnimatedTextLayer", "DefaultTextAnimator"]


class DefaultTextAnimator(TextAnimator):
    """Evaluates `typewriter`, `word_pop`, and `line_rise` progress.

    >>> DefaultTextAnimator().visible_text("one two three", 0.5, "word_pop")
    'one two'
    """

    def visible_text(self, text: str, progress: float, mode: str = "word_pop") -> str:
        u = max(0.0, min(1.0, progress))
        if mode == "typewriter":
            return text[:max(1, round(len(text) * u))] if u > 0 else ""
        if mode == "word_pop":
            words = text.split()
            if not words:
                return ""
            return " ".join(words[:max(1, round(len(words) * u))]) if u > 0 else ""
        if mode == "line_rise":
            return text
        raise VidkitError(f"unknown text animation mode {mode!r}", fix="use typewriter, word_pop, or line_rise")

    def offset_y(self, progress: float, mode: str = "line_rise") -> float:
        u = max(0.0, min(1.0, progress))
        if mode == "line_rise":
            return round(24.0 * (1.0 - (1.0 - (1.0 - u) ** 2)), 2) if u < 1.0 else 0.0
        return 0.0


class AnimatedTextLayer(Layer):
    """Draws text with `TextAnimator`; `bounds()` reserves full-sentence box for `LINT-OVERLAP`.

    >>> AnimatedTextLayer("hi", Span(0, 1), (100, 100), TextStyle((255, 255, 255))).kind == LayerKind.TEXT
    True
    """

    def __init__(self, text: str, span: Span, pos: tuple[int, int], style: TextStyle,
                 mode: str = "word_pop", animator: TextAnimator | None = None, stagger_s: float = 0.6, size: int = 32) -> None:
        self._text, self._span, self._pos, self._style = text, span, pos, style
        self._mode, self._size = mode, size
        self._anim = animator or DefaultTextAnimator()
        self._stagger_s = max(0.05, stagger_s)

    @property
    def kind(self) -> LayerKind: return LayerKind.TEXT
    @property
    def span(self) -> Span: return self._span
    @property
    def source(self) -> str: return ""
    @property
    def text(self) -> str: return self._text
    @property
    def moving(self) -> bool: return True

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        font = ctx.fonts.load_role("body", self._size)
        w, h = ctx.text.measure([self._text], font)
        return Rect(self._pos[0], self._pos[1], self._pos[0] + w, self._pos[1] + h)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        prog = (t - self._span.start) / self._stagger_s
        shown = self._anim.visible_text(self._text, prog, self._mode)
        if not shown:
            return
        dy = round(self._anim.offset_y(prog, self._mode))
        font = ctx.fonts.load_role("body", self._size)
        w, h = ctx.text.measure([shown], font)
        patch = ctx.text.render(canvas.size, shown, font, (self._pos[0] + w / 2.0, self._pos[1] + dy + h / 2.0), self._style)
        canvas.composite(patch)
