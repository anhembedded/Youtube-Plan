"""MeshWarp: bends a picture with a displacement field using the Pillow MESH transform (VK-136); no OpenCV needed (D-116)."""
from __future__ import annotations

from PIL import Image

from vidkit.core import VidkitError

from ..contracts.warp_field import MeshWarper, WarpField

__all__ = ["MeshWarp", "MAX_GRID"]

MAX_GRID = 64


class MeshWarp(MeshWarper):
    """Cuts the picture into `grid` x `grid` cells and maps each from a quad shifted by the field, so no hole opens (each target cell is filled from the source).

    >>> MeshWarp(8).grid
    8
    """

    def __init__(self, grid: int = 16) -> None:
        if not 2 <= grid <= MAX_GRID:
            raise VidkitError(f"warp grid {grid} is outside 2..{MAX_GRID}", fix=f"write `grid` between 2 and {MAX_GRID} (a finer grid costs more)")
        self._grid = grid

    @property
    def grid(self) -> int:
        return self._grid

    def apply(self, image: Image.Image, field: WarpField, t: float, amount: float = 1.0) -> Image.Image:
        """The warped copy of `image`; `amount` 0..1 scales the field (0 returns the picture unchanged)."""
        if amount <= 0.0:
            return image
        w, h = image.size
        n = self._grid
        xs, ys = [round(w * i / n) for i in range(n + 1)], [round(h * j / n) for j in range(n + 1)]

        def source(ix: int, iy: int) -> tuple[float, float]:
            dx, dy = field.displacement(xs[ix] / w, ys[iy] / h, t)
            return min(float(w), max(0.0, xs[ix] - dx * amount * w)), min(float(h), max(0.0, ys[iy] - dy * amount * h))   # stay inside the picture: no hole at the edge

        mesh = []
        for j in range(n):
            for i in range(n):
                nw, sw, se, ne = source(i, j), source(i, j + 1), source(i + 1, j + 1), source(i + 1, j)
                mesh.append(((xs[i], ys[j], xs[i + 1], ys[j + 1]), (*nw, *sw, *se, *ne)))
        return image.transform(image.size, Image.MESH, mesh, Image.BILINEAR)
