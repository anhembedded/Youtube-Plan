"""Panel-local picture placement for `vidkit.comic` (VK-175)."""
from __future__ import annotations

import math

from PIL import Image

__all__ = ["fit_panel_content", "view_box"]


def view_box(iw: int, ih: int, bw: int, bh: int, focal: tuple[float, float], zoom: float) -> tuple[float, float, float, float]:
    """The part `(left, top, right, bottom)` of an `iw` x `ih` picture shown in a `bw` x `bh` box: cover scale times `zoom`, `focal` at the centre, always inside the picture.

    >>> view_box(40, 20, 20, 10, (0.5, 0.5), 1.0)
    (0.0, 0.0, 40.0, 20.0)
    """
    scale = max(bw / iw, bh / ih) * zoom
    vw, vh = bw / scale, bh / scale
    left = max(0.0, min(focal[0] * iw - vw / 2, iw - vw))
    top = max(0.0, min(focal[1] * ih - vh / 2, ih - vh))
    return left, top, left + vw, top + vh


def fit_panel_content(src: Image.Image, poly: tuple[tuple[float, float], ...], focal: tuple[float, float], zoom: float, canvas: tuple[int, int]) -> tuple[Image.Image, tuple[int, int]] | None:
    """Crop `src` for the bounding box of `poly` (cover fit, one scale for both axes, `focal` kept at the centre as far as the picture allows), resampling only the part that falls
    on a `canvas` of the given size, so an enormous or far-off panel costs no more than the canvas. Returns the crop with its top-left corner, or None when nothing is visible.

    >>> img, corner = fit_panel_content(Image.new("RGBA", (40, 20)), ((10, 10), (30, 10), (30, 20), (10, 20)), (0.5, 0.5), 1.0, (64, 36))
    >>> img.size, corner
    ((20, 10), (10, 10))
    """
    x0, y0 = math.floor(min(p[0] for p in poly)), math.floor(min(p[1] for p in poly))
    bw, bh = max(1, math.ceil(max(p[0] for p in poly)) - x0), max(1, math.ceil(max(p[1] for p in poly)) - y0)
    vx0, vy0, vx1, vy1 = max(x0, 0), max(y0, 0), min(x0 + bw, canvas[0]), min(y0 + bh, canvas[1])
    if vx0 >= vx1 or vy0 >= vy1:
        return None
    left, top, right, bottom = view_box(*src.size, bw, bh, focal, zoom)
    sx, sy = (right - left) / bw, (bottom - top) / bh
    box = (left + (vx0 - x0) * sx, top + (vy0 - y0) * sy, left + (vx1 - x0) * sx, top + (vy1 - y0) * sy)
    return src.resize((vx1 - vx0, vy1 - vy0), Image.Resampling.LANCZOS, box=box), (vx0, vy0)
