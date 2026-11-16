"""The abstract layer that draws once and reuses the small drawn patch (EPIC-014)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Callable, Hashable

from PIL import Image

from vidkit.core import Canvas, Ctx
from vidkit.scene import Layer

from ..models.ink import Ink

__all__ = ["InkLayer"]


class InkLayer(Layer):
    """A layer whose picture does not change between frames of the same size and context. A subclass draws a full-frame RGBA image once in a function it passes to
    `_ink(key, size, ctx, make)`; the base crops it to the bounding box, measures the ink, keeps the last few in its own store and shows them with `_show`, so
    a frame only composites a small patch (`Canvas.composite` with an `origin`). `clear_cache()` frees the store (before a scene is sent to a worker).
    A subclass calls `super().__init__()`.

    >>> sorted(InkLayer.__abstractmethods__)
    ['draw', 'kind', 'source', 'span', 'text']
    """
    _LIMIT = 2

    def __init__(self) -> None:
        self._cache: OrderedDict[Hashable, tuple[tuple, Ink]] = OrderedDict()

    def _ink(self, key: Hashable, size: tuple[int, int], ctx: Ctx, make: Callable[[], Image.Image]) -> Ink:
        """The ink for `key` drawn by `make()` on a frame of `size`; reused only while the theme, the font source and the text renderer are the same (VK-01)."""
        deps = (ctx.theme, ctx.fonts, ctx.text)
        hit = self._cache.get((key, size))
        if hit is not None and all(a is b or a == b for a, b in zip(hit[0], deps)):
            self._cache.move_to_end((key, size))
            return hit[1]
        full = make()
        box = full.getbbox()
        ink = Ink(full.crop(box), box[:2], ctx.text.ink_bounds(full)) if box else Ink(None, (0, 0), None)
        self._cache[(key, size)] = (deps, ink)
        while len(self._cache) > self._LIMIT:
            self._cache.popitem(last=False)
        return ink

    @staticmethod
    def _show(canvas: Canvas, ink: Ink, opacity: float = 1.0) -> None:
        """Composite the patch at its place, scaling its alpha by `opacity`."""
        if ink.image is not None:
            canvas.composite(ink.image, opacity, ink.origin)

    def clear_cache(self) -> None:
        self._cache.clear()
