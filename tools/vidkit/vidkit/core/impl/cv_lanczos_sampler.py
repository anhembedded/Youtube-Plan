"""Draws a crop of a picture into a frame using OpenCV warpAffine with Lanczos interpolation (EPIC-014E, D-116)."""
from __future__ import annotations

from collections import OrderedDict

from PIL import Image

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None

from ..contracts.image_sampler import ImageSampler
from ..models.camera import Crop
from ..models.types import Frame, Picture
from .padded_lanczos_sampler import PaddedLanczosSampler

__all__ = ["CvLanczosSampler"]


class CvLanczosSampler(ImageSampler):
    """OpenCV `warpAffine` with `cv2.INTER_LANCZOS4` and constant border of backdrop colour.
    Fast vectorised crop sampling with pure Pillow fallback when OpenCV is missing (EPIC-014E, D-116).

    >>> pic = Picture(Image.new("RGBA", (40, 40), (200, 0, 0, 255)), (9, 8, 7))
    >>> frame = CvLanczosSampler().sample(pic, Crop(-20, -20, 80), (40, 40))
    >>> (frame.getpixel((0, 0)), frame.getpixel((20, 20)))
    ((9, 8, 7, 255), (200, 0, 0, 255))
    """

    def __init__(self, max_cached: int = 16) -> None:
        if max_cached < 1:
            raise ValueError("the sampler cache must hold at least one copy")
        self._max = max_cached
        self._cache: OrderedDict[tuple, tuple[Picture, object]] = OrderedDict()
        self._fallback = PaddedLanczosSampler(max_cached) if cv2 is None or np is None else None

    def _array_of(self, picture: Picture) -> object:
        key = (id(picture), "arr")
        hit = self._cache.get(key)
        if hit is not None and hit[0] is picture:
            self._cache.move_to_end(key)
            return hit[1]
        base = Image.new("RGB", picture.image.size, picture.backdrop)
        base.paste(picture.image.convert("RGBA"), (0, 0), picture.image.convert("RGBA"))
        arr = np.asarray(base)
        self._cache[key] = (picture, arr)
        while len(self._cache) > self._max:
            self._cache.popitem(last=False)
        return arr

    def sample(self, picture: Picture, crop: Crop, frame_size: tuple[int, int]) -> Frame:
        if cv2 is None or np is None or self._fallback is not None:
            if self._fallback is None:
                self._fallback = PaddedLanczosSampler(self._max)
            return self._fallback.sample(picture, crop, frame_size)
        w, h = frame_size
        arr = self._array_of(picture)
        cw = crop.width
        ch = cw * h / w
        sx = w / cw
        sy = h / ch
        tx = -crop.left * sx
        ty = -crop.top * sy
        matrix = np.array([[sx, 0.0, tx], [0.0, sy, ty]], dtype=np.float32)
        res = cv2.warpAffine(arr, matrix, (w, h), flags=cv2.INTER_LANCZOS4,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=picture.backdrop)
        return Image.fromarray(res, "RGB").convert("RGBA")
