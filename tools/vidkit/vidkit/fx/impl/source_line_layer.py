"""The on-screen source line every picture needs (CH-9 item 7, VK-16)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, TextStyle
from vidkit.scene import Layer

__all__ = ["SourceLineLayer"]


class SourceLineLayer(Layer):
    """A small fixed line near the top of the frame.

    >>> SourceLineLayer("The Met", (0.0, 2.0)).kind
    'source_line'
    """
    kind = "source_line"
    source = ""

    def __init__(self, text: str, span: tuple[float, float], base_size: int = 30) -> None:
        self._text, self._span, self._base = text, span, base_size

    @property
    def text(self) -> str:
        return self._text

    @property
    def span(self) -> tuple[float, float]:
        return self._span

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        font = ctx.fonts.load(max(8, round(self._base * w / ctx.theme.reference_width)), bold=False)
        layer = ctx.text.render(canvas.size, self._text, font, (w / 2, ctx.theme.source_y * h / ctx.theme.reference_height), TextStyle(ctx.theme.text, 255, ctx.theme.stroke,
                                max(1, round(2 * w / ctx.theme.reference_width))))
        canvas.composite(layer)
