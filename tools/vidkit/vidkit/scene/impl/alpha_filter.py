"""Helpers for layers that filter what lies below them and must keep its transparency (D-200 PRB-3, VK-142)."""
from __future__ import annotations

from PIL import Image, ImageChops

__all__ = ["split_alpha", "join_alpha", "grow_alpha"]


def split_alpha(image: Image.Image) -> tuple[Image.Image, Image.Image | None]:
    """The colour of `image` as RGB and its alpha channel, or `None` for the alpha when it is 255 everywhere (the usual frame, so nothing extra is done).

    >>> split_alpha(Image.new("RGBA", (2, 2), (1, 2, 3, 255)))[1] is None
    True
    """
    if image.mode != "RGBA":
        return image.convert("RGB"), None
    alpha = image.getchannel("A")
    return image.convert("RGB"), (None if alpha.getextrema()[0] == 255 else alpha)


def join_alpha(rgb: Image.Image, alpha: Image.Image | None) -> Image.Image:
    """The filtered colour with its alpha back as an RGBA image.

    >>> join_alpha(Image.new("RGB", (1, 1), (9, 9, 9)), None).getpixel((0, 0))
    (9, 9, 9, 255)
    """
    out = rgb.convert("RGBA")
    if alpha is not None:
        out.putalpha(alpha)
    return out


def grow_alpha(alpha: Image.Image | None, before: Image.Image, after: Image.Image) -> Image.Image | None:
    """Raise `alpha` where a filter added light (`after` brighter than `before`), so a glow spreads past the shape that made it; `None` stays `None`.

    >>> grow_alpha(None, Image.new("RGB", (1, 1)), Image.new("RGB", (1, 1), (9, 9, 9))) is None
    True
    """
    if alpha is None:
        return None
    r, g, b = ImageChops.subtract(after, before).split()
    return ImageChops.lighter(alpha, ImageChops.lighter(ImageChops.lighter(r, g), b))
