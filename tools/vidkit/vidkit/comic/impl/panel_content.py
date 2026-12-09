"""Panel-local picture placement for `vidkit.comic` (VK-175)."""
from __future__ import annotations

import math

from PIL import Image

__all__ = ["fit_panel_content"]


def fit_panel_content(src: Image.Image, poly: tuple[tuple[float, float], ...], focal: tuple[float, float], zoom: float) -> tuple[Image.Image, tuple[int, int]]:
    """Crop `src` to the bounding box of `poly` (cover fit, one scale for both axes, `focal` kept at the centre as far as the picture allows) and return the crop with its top-left corner.

    >>> img, corner = fit_panel_content(Image.new("RGBA", (40, 20)), ((10, 10), (30, 10), (30, 20), (10, 20)), (0.5, 0.5), 1.0)
    >>> img.size, corner
    ((20, 10), (10, 10))
    """
    x0, y0 = math.floor(min(p[0] for p in poly)), math.floor(min(p[1] for p in poly))
    bw, bh = max(1, math.ceil(max(p[0] for p in poly)) - x0), max(1, math.ceil(max(p[1] for p in poly)) - y0)
    iw, ih = src.size
    scale = max(bw / iw, bh / ih) * zoom
    vw, vh = bw / scale, bh / scale
    left = min(max(focal[0] * iw - vw / 2, 0.0), iw - vw)
    top = min(max(focal[1] * ih - vh / 2, 0.0), ih - vh)
    crop = src.resize((bw, bh), Image.Resampling.LANCZOS, box=(left, top, left + vw, top + vh))
    return crop, (x0, y0)
