"""NullLayer: draws nothing, carries a motion for other layers to follow (VK-128)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Span

from ..contracts.layer import Layer
from ..models.layer_kind import LayerKind

__all__ = ["NullLayer"]


class NullLayer(Layer):
    """A layer with a span and no picture; wrapped in `AnimatedLayer` it becomes a handle that children follow.

    >>> NullLayer(Span(0.0, 1.0)).text
    ''
    """

    def __init__(self, span: Span) -> None:
        self._span = span

    @property
    def kind(self) -> LayerKind:
        return LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return ""

    @property
    def blank(self) -> bool:
        return True

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        return None
