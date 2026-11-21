"""FX-07, FX-09 and FX-10: translucent text cards."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace

from vidkit.core import Canvas, Ctx, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.card_painter import CardPainter
from ..contracts.overlay import Overlay
from ..models.card_line import CardLine
from .column_card_painter import ColumnCardPainter
from .column_span import column_span
from .drawing import fade
from .bare_card_painter import BareCardPainter
from .panel_card_painter import PanelCardPainter

__all__ = ["InfoCard", "QuestionCard", "TwoLayerCard"]


class InfoCard(Overlay):
    """A context card in the upper part of the frame (a date, a place, a label). `y` is a fraction of the frame height. With `panel=False` only the text is drawn, no panel
    (faint figures on black stay faint instead of turning into grey boxes, VK-81). With `column` ("left", "right" or a pair of fractions of the frame width) the card is centred in
    that column and wraps its text inside it, at the same text size, so two cards can stand side by side.

    >>> InfoCard(["1,200 BCE"], (0.0, 2.0)).fx_id
    'FX-07'
    """
    fx_id, title = "FX-07", "Info card"
    kind, source = LayerKind.TEXT, ""
    pulse = None
    default_size = 54

    def __init__(self, lines: Sequence[str | CardLine], span: Span | tuple[float, float], y: float = 0.26, edge: float = 0.45, painter: CardPainter | None = None,
                 size: int | None = None, opacity: float = 1.0, emphasis: Sequence[tuple[str, float]] = (), column: str | Sequence[float] | None = None, panel: bool = True) -> None:
        if not 0.0 <= opacity <= 1.0:
            raise VidkitError(f"card opacity {opacity} is outside 0..1", fix="write an opacity between 0 and 1")
        self._lines, self._span, self._y, self._edge = tuple(lines), Span.from_value(span), y, edge
        self._opacity, self._emphasis = opacity, tuple(sorted(((str(t), float(a)) for t, a in emphasis), key=lambda x: x[1]))
        self._check_emphasis()
        self.size = size or self.default_size
        self._painter = BareCardPainter() if not panel else painter if painter is not None else PanelCardPainter()
        span_of_column = column_span(column, self.fx_id)
        if span_of_column is not None and span_of_column != (0.0, 1.0):
            self._painter = ColumnCardPainter(self._painter, *span_of_column)

    def _get_painter(self, ctx: Ctx) -> CardPainter:
        return self._painter

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return " ".join(x.text if isinstance(x, CardLine) else x for x in self._lines)

    def _check_emphasis(self) -> None:
        texts = [x.text if isinstance(x, CardLine) else str(x) for x in self._lines]
        for phrase, _ in self._emphasis:
            if not phrase.strip() or not any(phrase.lower() in x.lower() for x in texts):
                raise VidkitError(f"the emphasis phrase {phrase!r} is not in the card text", fix="write the phrase exactly as it appears in one line of the card")

    def _lines_at(self, t: float) -> tuple[str | CardLine, ...]:
        """The lines with the phrases whose emphasis is due at `t` marked on the line that holds them (VK-80)."""
        due = [phrase for phrase, at in self._emphasis if at <= t]
        if not due:
            return self._lines
        out = []
        for x in self._lines:
            line = x if isinstance(x, CardLine) else CardLine(str(x))
            marks = tuple(p for p in due if p.lower() in line.text.lower())
            out.append(replace(line, marks=marks) if marks else x)
        return tuple(out)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge) * self._opacity

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return self._get_painter(ctx).box(size, ctx, self._lines, max(0.0, t - self._span[0]), self._y, self.size) if self.amount(t) > 0 else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a > 0:
            self._get_painter(ctx).paint(canvas, ctx, self._lines_at(t), t - self._span[0], a, self._y, self.size, self.pulse)

    @property
    def static_spans(self) -> tuple[Span, ...]:
        if self.pulse is not None and self._painter.supports_pulse:
            return ()
        s = self._span.start + max(self._edge, self._painter.slide_seconds)
        e = self._span.end - self._edge
        if s >= e:
            return ()
        cuts = [s] + [at for _, at in self._emphasis if s < at < e] + [e]
        return tuple(Span(a, b) for a, b in zip(cuts, cuts[1:]) if a < b)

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

    def __init__(self, lines: Sequence[str | CardLine], span: Span | tuple[float, float], y: float = 0.62, edge: float = 0.45, painter: CardPainter | None = None, size: int | None = None,
                 opacity: float = 1.0, emphasis: Sequence[tuple[str, float]] = (), column: str | Sequence[float] | None = None, panel: bool = True) -> None:
        super().__init__(lines, span, y, edge, painter, size, opacity, emphasis, column, panel)


class TwoLayerCard(InfoCard):
    """The closing card: the object's name on the first line and its credit on the second, shown long and faded out slowly.

    >>> TwoLayerCard(["Short sword", "The Met"], (0.0, 4.0)).fx_id
    'FX-10'
    """
    fx_id, title = "FX-10", "Two-layer card"
    default_size = 60

    def __init__(self, lines: Sequence[str | CardLine], span: Span | tuple[float, float], y: float = 0.5, edge: float = 0.8, painter: CardPainter | None = None, size: int | None = None,
                 opacity: float = 1.0, emphasis: Sequence[tuple[str, float]] = (), column: str | Sequence[float] | None = None, panel: bool = True) -> None:
        super().__init__(lines, span, y, edge, painter, size, opacity, emphasis, column, panel)
