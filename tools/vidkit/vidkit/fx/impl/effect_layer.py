"""EffectLayer: runs named light effects over everything drawn below it (VK-132, D-199 section 3.5)."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image

from vidkit.core import Canvas, Ctx, Span
from vidkit.scene import Layer, LayerKind, grow_alpha, join_alpha, split_alpha

from ..contracts.light_effect import LightEffect

__all__ = ["EffectLayer"]


class EffectLayer(Layer):
    """Reads the canvas as drawn so far, passes it through each effect in order, and writes it back mixed by `strength`.

    >>> EffectLayer(Span(0.0, 1.0), []).detail
    'effects: none'
    """

    def __init__(self, span: Span, effects: Sequence[LightEffect], strength: float = 1.0) -> None:
        self._span, self._effects, self._strength = span, tuple(effects), strength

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
    def detail(self) -> str:
        """The effects and their numbers in one line, for `--info` (VK-132)."""
        return "effects: " + (" | ".join(e.describe() for e in self._effects) or "none")

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self._effects or self._strength <= 0.0:
            return
        below, alpha = split_alpha(canvas.image)
        local = min(1.0, max(0.0, (t - self._span[0]) / max(1e-9, self._span[1] - self._span[0])))
        out = below
        for effect in self._effects:
            before, out = out, effect.apply(out, t, local)
            if getattr(effect, "grows", False):
                alpha = grow_alpha(alpha, before, out)
        if self._strength < 1.0:
            out = Image.blend(below, out, self._strength)
        canvas.replace(join_alpha(out, alpha))
