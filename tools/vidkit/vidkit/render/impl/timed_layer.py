"""Layer wrapper that measures draw duration."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Rect, Span
from vidkit.scene import Layer, LayerKind

from ..contracts.layer_profiler import LayerProfiler
from ..contracts.stopwatch import Stopwatch

__all__ = ["TimedLayer"]


class TimedLayer(Layer):
    """Delegates all layer behavior to wrapped layer while recording draw time.

    >>> from vidkit.scene import FnLayer
    >>> from vidkit.render import MemoryLayerProfiler, MonotonicStopwatch
    >>> tl = TimedLayer(FnLayer(lambda t: None, (0.0, 1.0)), MonotonicStopwatch(), MemoryLayerProfiler())
    >>> (tl.span.start, tl.span.end)
    (0.0, 1.0)
    """

    def __init__(self, layer: Layer, stopwatch: Stopwatch, profiler: LayerProfiler) -> None:
        self._layer = layer
        self._watch = stopwatch
        self._profiler = profiler

    @property
    def kind(self) -> LayerKind:
        return self._layer.kind

    @property
    def span(self) -> Span:
        return self._layer.span

    @property
    def source(self) -> str:
        return self._layer.source

    @property
    def text(self) -> str:
        return self._layer.text

    @property
    def known(self) -> bool:
        return self._layer.known

    @property
    def moving(self) -> bool:
        return self._layer.moving

    @property
    def min_luma(self) -> float | None:
        return self._layer.min_luma

    @property
    def plane(self) -> str | None:
        return self._layer.plane

    @property
    def transitions(self) -> tuple[Span, ...]:
        return self._layer.transitions

    @property
    def static_spans(self) -> tuple[Span, ...]:
        return self._layer.static_spans

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return self._layer.bounds(t, ctx, size)

    def protected_regions(self, t: float, size: tuple[int, int]) -> tuple[Rect, ...]:
        return self._layer.protected_regions(t, size)

    @property
    def glyph_only(self) -> bool:
        return self._layer.glyph_only

    def active(self, t: float) -> bool:
        return self._layer.active(t)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        start = self._watch.seconds()
        try:
            self._layer.draw(canvas, t, ctx)
        finally:
            elapsed = self._watch.seconds() - start
            self._profiler.record_layer(self._layer.__class__.__name__, elapsed)

    def footage_clips(self):
        return self._layer.footage_clips()

    def clear_cache(self) -> None:
        """Delegates clear_cache to the wrapped layer (PRB-5, EPIC-016F)."""
        self._layer.clear_cache()
