"""Raster work done only where there is something to draw: thick polygon outlines in their own box and blurs over the ink alone (EPIC-052A, PF-1)."""
from __future__ import annotations

from math import ceil, floor

from PIL import Image, ImageDraw, ImageFilter

__all__ = ["blur_over_ink", "outline_polygon"]

WHOLE_FRAME_SHARE = 0.6      # a polygon box over this share of the frame is drawn on the frame itself, as before


def outline_polygon(image: Image.Image, pts: list[tuple[float, float]], ink: tuple[int, ...], width: int) -> None:
    """Draws the outline of a polygon on `image`, pixel for pixel as `ImageDraw.polygon(pts, outline=ink, width=width)` does, but on a tile the size of the polygon's
    own box. Pillow builds a mask of the whole frame for a width above 1, which costs about 350 frame-sized images a frame on a map; the tile is the box of the points
    grown by `2 * width + 2` pixels, cut from the image, drawn on with the points moved by whole pixels (exact for floats), and pasted back. A box that lies outside the
    image draws nothing; one over 60 % of the frame is drawn on the frame.

    >>> a, b = Image.new("RGBA", (40, 30)), Image.new("RGBA", (40, 30))
    >>> pts = [(5.5, 4.25), (30.0, 8.0), (12.75, 25.5)]
    >>> ImageDraw.Draw(a).polygon(pts, outline=(9, 8, 7, 255), width=3); outline_polygon(b, pts, (9, 8, 7, 255), 3)
    >>> a.tobytes() == b.tobytes()
    True
    """
    if width <= 1 or not pts:
        ImageDraw.Draw(image).polygon(pts, outline=ink, width=width)
        return
    w, h = image.size
    pad = width * 2 + 2
    x0, y0 = max(0, floor(min(p[0] for p in pts)) - pad), max(0, floor(min(p[1] for p in pts)) - pad)
    x1, y1 = min(w, ceil(max(p[0] for p in pts)) + pad), min(h, ceil(max(p[1] for p in pts)) + pad)
    if x1 <= x0 or y1 <= y0:
        return
    if (x1 - x0) * (y1 - y0) > WHOLE_FRAME_SHARE * w * h:
        ImageDraw.Draw(image).polygon(pts, outline=ink, width=width)
        return
    tile = image.crop((x0, y0, x1, y1))
    ImageDraw.Draw(tile).polygon([(x - x0, y - y0) for x, y in pts], outline=ink, width=width)
    image.paste(tile, (x0, y0))


def blur_over_ink(layer: Image.Image, radius: float) -> tuple[Image.Image, tuple[int, int]] | None:
    """The Gaussian blur of an RGBA `layer`, cut to the ink and a margin of `4 * radius + 4` pixels, with the corner where it goes: composite it with
    `base.alpha_composite(cut, dest=corner)`. Outside the cut the blur of a transparent surround is transparent, so the result is the same as blurring the frame.
    `None` when the layer holds no ink.

    >>> layer = Image.new("RGBA", (60, 60)); layer.putpixel((30, 30), (200, 100, 50, 255))
    >>> cut, corner = blur_over_ink(layer, 3)
    >>> base, full = Image.new("RGBA", (60, 60), (1, 2, 3, 255)), Image.new("RGBA", (60, 60), (1, 2, 3, 255))
    >>> base.alpha_composite(cut, dest=corner); full.alpha_composite(layer.filter(ImageFilter.GaussianBlur(3)))
    >>> base.tobytes() == full.tobytes()
    True
    """
    box = layer.getbbox()
    if box is None:
        return None
    margin = ceil(4 * radius) + 4
    w, h = layer.size
    x0, y0, x1, y1 = max(0, box[0] - margin), max(0, box[1] - margin), min(w, box[2] + margin), min(h, box[3] + margin)
    return layer.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(radius)), (x0, y0)
