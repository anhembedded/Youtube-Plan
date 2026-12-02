"""WarpLayer: bends everything drawn below it with a wave, a bend or pins (VK-136, D-199 section 3.9)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Easing, LinearEasing, Span

from vidkit.scene import Layer, LayerKind

from ..contracts.warp_field import WarpField
from .mesh_warp import MeshWarp

__all__ = ["WarpLayer"]


class WarpLayer(Layer):
    """Reads the canvas as drawn so far, warps it by `field` scaled by an easing over the span (0 at the start, 1 at the end), and writes it back.

    >>> WarpLayer.kind.fget.__name__
    'kind'
    """

    def __init__(self, span: Span, field: WarpField, grid: int = 8, easing: Easing | None = None) -> None:
        self._span, self._field, self._mesh, self._easing = span, field, MeshWarp(grid), easing or LinearEasing()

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
    def moving(self) -> bool:
        return True

    def _amount(self, t: float) -> float:
        return self._easing.value(min(1.0, max(0.0, (t - self._span[0]) / max(1e-9, self._span[1] - self._span[0]))))

    def detail_at(self, t: float) -> str | None:
        """For `--info`: the field, the grid and how much of it is applied at `t` (VK-136)."""
        return f"warp {self._field.describe()}; grid {self._mesh.grid}; applied {self._amount(t):.2f}"

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        amount = self._amount(t)
        if amount <= 0.0:
            return
        canvas.paste(self._mesh.apply(canvas.image.convert("RGB"), self._field, t, amount).convert("RGBA"), (0, 0))
