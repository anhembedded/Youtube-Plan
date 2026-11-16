"""Reuse of text layers that do not change from frame to frame (EPIC-014A, D-116)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Callable, Hashable

from PIL import Image

__all__ = ["cached_layer"]


def cached_layer(store: OrderedDict, key: Hashable, deps: tuple, make: Callable[[], Image.Image], limit: int = 8) -> Image.Image:
    """The layer for `key` drawn with `deps` from the layer's own `store` (an `OrderedDict` kept in the instance, no global state), keeping the last `limit`.

    A hit returns the very same image, so the frame is the same pixel for pixel (VK-01). A layer is reused only while the theme, the font source and the text
    renderer it was drawn with (`deps`) are the same; users never change the image (`Canvas.composite` reads it). `make()` draws it on a miss.

    >>> store, deps = OrderedDict(), (object(),)
    >>> make = lambda: Image.new("RGBA", (2, 2))
    >>> cached_layer(store, "a", deps, make) is cached_layer(store, "a", deps, make)
    True
    """
    hit = store.get(key)
    if hit is not None and len(hit[0]) == len(deps) and all(a is b or a == b for a, b in zip(hit[0], deps)):
        store.move_to_end(key)
        return hit[1]
    image = make()
    box = image.getbbox()
    image._patch = (image.crop(box), box[:2]) if box else None
    store[key] = (deps, image)
    while len(store) > limit:
        store.popitem(last=False)
    return image
