"""FX-07, FX-09 and FX-10: translucent text cards."""
from __future__ import annotations

from collections.abc import Sequence

from vidkit.core import Canvas, Ctx, Rect, Span
from vidkit.scene import LayerKind

from ..contracts.card_painter import CardPainter
from ..contracts.overlay import Overlay
from ..models.card_line import CardLine
from .drawing import fade
from .panel_card_painter import PanelCardPainter

__all__ = ["InfoCard", "QuestionCard", "TwoLayerCard"]


class InfoCard(Overlay):
    """A context card in the upper part of the frame (a date, a place, a label). `y` is a fraction of the frame height.

    >>> InfoCard(["1,200 BCE"], (0.0, 2.0)).fx_id
    'FX-07'
    """
    fx_id, title = "FX-07", "Info card"
    kind, source = LayerKind.TEXT, ""
    pulse = None
    default_size = 54

    def __init__(self, lines: Sequence[str | CardLine], span: Span | tuple[float, float], y: float = 0.26, edge: float = 0.45, painter: CardPainter | None = None,
                 size: int | None = None) -> None:
        self._lines, self._span, self._y, self._edge = tuple(lines), Span.from_value(span), y, edge
        self.size = size or self.default_size
        self._painter = painter if painter is not None else PanelCardPainter()

    def _get_painter(self, ctx: Ctx) -> CardPainter:
        return self._painter

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return " ".join(x.text if isinstance(x, CardLine) else x for x in self._lines)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return self._get_painter(ctx).box(size, ctx, self._lines, max(0.0, t - self._span[0]), self._y, self.size) if self.amount(t) > 0 else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a > 0:
            self._get_painter(ctx).paint(canvas, ctx, self._lines, t - self._span[0], a, self._y, self.size, self.pulse)

    @property
    def static_spans(self) -> tuple[Span, ...]:
        if self.pulse is not None and self._painter.supports_pulse:
            return ()
        s = self._span.start + max(self._edge, self._painter.slide_seconds)
        e = self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def clear_cache(self) -> None:
        self._painter.clear_cache()


class QuestionCard(InfoCard):
    """A large card with a question at the lower middle of the frame; a ring around it pulses (every 1.2 s) while it is shown.

    >>> QuestionCard(["Why?"], (0.0, 2.0)).fx_id
    'FX-09'
    """
    fx_id, title = "FX-09", "Question card"
    pulse, default_size = 1.2, 66

    @property
    def moving(self) -> bool:
        return True

    def __init__(self, lines: Sequence[str | CardLine], span: Span | tuple[float, float], y: float = 0.62, edge: float = 0.45, painter: CardPainter | None = None, size: int | None = None) -> None:
        super().__init__(lines, span, y, edge, painter, size)


class TwoLayerCard(InfoCard):
    """The closing card: the object's name on the first line and its credit on the second, shown long and faded out slowly.

    >>> TwoLayerCard(["Short sword", "The Met"], (0.0, 4.0)).fx_id
    'FX-10'
    """
    fx_id, title = "FX-10", "Two-layer card"
    default_size = 60

    def __init__(self, lines: Sequence[str | CardLine], span: Span | tuple[float, float], y: float = 0.5, edge: float = 0.8, painter: CardPainter | None = None, size: int | None = None) -> None:
        super().__init__(lines, span, y, edge, painter, size)
