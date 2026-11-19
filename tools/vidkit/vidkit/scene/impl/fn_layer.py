"""A bridge for old frame functions."""
from __future__ import annotations

from collections.abc import Callable

from vidkit.core import Canvas, Ctx, Frame, Span

from ..contracts.layer import Layer
from ..models.layer_kind import LayerKind

__all__ = ["FnLayer"]


class FnLayer(Layer):
    """Wraps an old `fn(t) -> image` (an opaque frame of the canvas size). Its metadata cannot be trusted (`known` is False) and it may keep
    state between frames, so it is not pure (scene design 5.6).

    >>> layer = FnLayer(lambda t: None, (0.0, 1.0))
    >>> (layer.kind.value, layer.known)
    ('legacy', False)
    """

    def __init__(self, fn: Callable[[float], Frame], span: Span | tuple[float, float]) -> None:
        self._fn, self._span = fn, Span.from_value(span)

    kind = LayerKind.LEGACY
    source = ""
    text = ""

    @property
    def span(self) -> Span:
        return self._span

    @property
    def known(self) -> bool:
        return False

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        image = self._fn(t)
        if image.size != canvas.size:
            raise ValueError(f"legacy frame is {image.size}, the canvas is {canvas.size}")
        canvas.paste(image.convert("RGB").convert("RGBA"), (0, 0))
