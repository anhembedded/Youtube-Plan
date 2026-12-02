"""GroupLayer: layers drawn together on one clear sheet, so a filter inside it touches only them (VK-142, D-200 PRB-2)."""
from __future__ import annotations

from typing import Sequence

from vidkit.core import Canvas, Ctx, Rect, Span

from ..contracts.layer import Layer
from ..models.errors import SceneError
from ..models.layer_kind import LayerKind

__all__ = ["GroupLayer"]


class GroupLayer(Layer):
    """Draws `children` bottom to top on a transparent sheet, then composites the sheet on the canvas. An `adjust`, `effect` or `warp` child reads only the children below it in the group.

    >>> GroupLayer(Span(0.0, 1.0), []).detail
    'group of 0 layers'
    """

    def __init__(self, span: Span, children: Sequence[Layer]) -> None:
        self._span, self._children = span, tuple(children)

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
    def children(self) -> tuple[Layer, ...]:
        """The layers of the group, bottom to top."""
        return self._children

    @property
    def detail(self) -> str:
        """For `--info`: how many layers the group holds."""
        return f"group of {len(self._children)} layers"

    @property
    def moving(self) -> bool:
        return any(c.moving for c in self._children)

    def footage_clips(self):
        return tuple(clip for c in self._children for clip in c.footage_clips())

    def clear_cache(self) -> None:
        for c in self._children:
            c.clear_cache()

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        boxes = [b for c in self._children if c.active(t) for b in (c.bounds(t, ctx, size),)]
        if not boxes or any(c.active(t) and c.bounds(t, ctx, size) is None for c in self._children):
            return None
        return Rect(min(b.x0 for b in boxes), min(b.y0 for b in boxes), max(b.x1 for b in boxes), max(b.y1 for b in boxes))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if ctx.canvas_factory is None:
            raise SceneError("GroupLayer requires ctx.canvas_factory", fix="set ctx.canvas_factory")
        sheet = ctx.canvas_factory.create_clear(canvas.size)
        for child in self._children:
            if child.active(t):
                child.draw(sheet, t, ctx)
        canvas.composite(sheet.image)
