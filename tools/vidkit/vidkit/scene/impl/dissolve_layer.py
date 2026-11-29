"""A cross-dissolve between two layers of one scene."""
from __future__ import annotations

from vidkit.core import Canvas, CanvasFactory, Ctx, Easing, Span

from ..contracts.layer import Layer
from ..contracts.transition import Transition
from ..models.errors import SceneError
from ..models.layer_kind import LayerKind

__all__ = ["DissolveLayer"]


class DissolveLayer(Layer):
    """Shows `layer_a`, mixes into `layer_b` over `[start, start + duration)` and then shows `layer_b` (VK-11). Both children draw at the same scene time,
    and the mix amount follows `t` continuously (it is not rounded to a frame), as the old `crossfade` did.

    >>> from vidkit.core import PillowFrameBlender, SmoothStep
    >>> from .crossfade import Crossfade
    >>> from .fn_layer import FnLayer
    >>> a = b = FnLayer(lambda t: None, (0.0, 2.0))
    >>> d = DissolveLayer(a, b, 1.0, 0.5, Crossfade(PillowFrameBlender()), SmoothStep())
    >>> (d.kind.value, d.amount(0.5), d.amount(1.25), d.amount(1.5))
    ('transition', 0.0, 0.5, 1.0)
    """

    def __init__(self, layer_a: Layer, layer_b: Layer, start: float, duration: float, transition: Transition, easing: Easing,
                 canvas_factory: CanvasFactory | None = None) -> None:
        if duration <= 0:
            raise SceneError(f"dissolve of {duration} s is not usable", fix="use a duration above 0")
        self._a, self._b, self._start, self._duration, self._transition, self._easing = layer_a, layer_b, start, duration, transition, easing
        self._canvas_factory = canvas_factory

    kind = LayerKind.TRANSITION
    source = ""
    text = ""

    @property
    def span(self) -> Span:
        return Span(min(self._a.span[0], self._b.span[0]), max(self._a.span[1], self._b.span[1]))

    @property
    def known(self) -> bool:
        return self._a.known and self._b.known

    @property
    def moving(self) -> bool:
        return self._a.moving or self._b.moving

    @property
    def transitions(self) -> tuple[Span, ...]:
        return (Span(self._start, self._start + self._duration),)

    def amount(self, t: float) -> float:
        """The mix amount `u` in 0..1 at scene time `t`: 0 before the dissolve, 1 from its end."""
        raw = (t - self._start) / self._duration
        return min(1.0, max(0.0, self._easing.value(raw))) if raw < 1.0 else 1.0

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if t < self._start:
            self._a.draw(canvas, t, ctx)
        elif t >= self._start + self._duration:
            self._b.draw(canvas, t, ctx)
        else:
            a, b = self._copy(canvas, ctx), self._copy(canvas, ctx)
            self._a.draw(a, t, ctx)
            self._b.draw(b, t, ctx)
            canvas.paste(self._transition.blend(a.image, b.image, self.amount(t)), (0, 0))

    def _copy(self, canvas: Canvas, ctx: Ctx) -> Canvas:
        factory = self._canvas_factory or ctx.canvas_factory
        if factory is None:
            raise SceneError("no CanvasFactory provided", fix="pass canvas_factory or set ctx.canvas_factory")
        twin = factory.create(canvas.size)
        twin.paste(canvas.image, (0, 0))
        return twin

    def footage_clips(self):
        return self._a.footage_clips() + self._b.footage_clips()

    def clear_cache(self) -> None:
        """Clears transient caches of both child layers (PRB-5, EPIC-016F)."""
        self._a.clear_cache()
        self._b.clear_cache()
