"""The Pillow warper: the resampling `Affine.warp` has always done (VK-155)."""
from __future__ import annotations

from PIL import Image

from ..contracts.image_warper import ImageWarper
from ..contracts.transform import Transform

__all__ = ["PillowImageWarper"]


class PillowImageWarper(ImageWarper):
    """Delegates to `transform.warp` (Pillow `AFFINE`, `BICUBIC`, with block averaging for a shrink of 2 or more).

    >>> from vidkit.core.impl.affine import Affine
    >>> PillowImageWarper().warp(Affine.translate(1, 0), Image.new("RGBA", (2, 2), (9, 9, 9, 255)), (4, 2)).size
    (4, 2)
    """

    def warp(self, transform: Transform, image: Image.Image, size: tuple[int, int]) -> Image.Image:
        return transform.warp(image, size)
