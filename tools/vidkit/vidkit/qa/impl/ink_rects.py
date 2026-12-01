"""The boxes of the ink a layer draws at one moment: the labels of a map, the text a layer reports itself (VK-08, VK-107)."""
from __future__ import annotations

from vidkit.core import Ctx, Rect

__all__ = ["ink_rects"]


def ink_rects(layer, local_t: float, ctx: Ctx, size: tuple[int, int]) -> list[tuple[str, Rect]]:
    """`(name, box)` of every piece of ink a map layer draws at `local_t` seconds into the layer, in frame pixels; a layer that reports none gives an empty list. `video-frame --info` and
    the overlap lint read the same boxes through this one function.

    >>> ink_rects(object(), 0.0, None, (4, 4))
    []
    """
    cur = layer._pushed(local_t) if hasattr(layer, "_pushed") else layer
    if hasattr(cur, "text_rects"):
        return cur.text_rects(ctx, size)
    if hasattr(cur, "label_rects"):
        return [(f"label[{k}]", Rect(*r)) for k, r in enumerate(cur.label_rects(size, ctx))]
    return []
