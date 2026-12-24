"""Draws a crop of a picture into a frame using OpenCV warpAffine with pre-reduction and SIMD interpolation (EPIC-014E, D-116)."""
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
from ..models.patch import ImagePatch
from ..contracts.picture_reference import PictureReference
from ..models.types import Colour, Picture
from .padded_lanczos_sampler import MAX_REDUCE, PaddedLanczosSampler

__all__ = ["CvCubicSampler", "CvLanczos4Sampler"]


class CvCubicSampler(ImageSampler):
    """OpenCV `warpAffine` with pre-reduction for wide views and SIMD `cv2.INTER_CUBIC` plus constant border of backdrop colour.
    Reference sampler per D-146 (EPIC-014E, EPIC-016I), with pure Pillow fallback when OpenCV is missing.

    >>> pic = Picture(Image.new("RGBA", (40, 40), (200, 0, 0, 255)), (9, 8, 7))
    >>> frame = CvCubicSampler().sample(pic, Crop(-20, -20, 80), (40, 40))
    >>> (frame.getpixel((0, 0)), frame.getpixel((20, 20)))
    ((9, 8, 7, 255), (200, 0, 0, 255))
    """

    interpolation_name = "cv2.INTER_CUBIC"
    _fast = True

    def __init__(self, max_cached: int = 16) -> None:
        if max_cached < 1:
            raise ValueError("the sampler cache must hold at least one copy")
        self._max = max_cached
        self._cache: OrderedDict[tuple, tuple[Picture | PictureReference, object]] = OrderedDict()
        self._fallback = PaddedLanczosSampler(max_cached) if cv2 is None or np is None else None

    def _cached(self, picture: Picture | PictureReference, key: tuple, make):
        full = (id(picture),) + key
        hit = self._cache.get(full)
        if hit is not None and hit[0] is picture:
            self._cache.move_to_end(full)
            return hit[1]
        arr = make()
        self._cache[full] = (picture, arr)
        while len(self._cache) > self._max:
            self._cache.popitem(last=False)
        return arr

    def clear_cache(self) -> None:
        """Clears transient sampler cache and fallback cache."""
        self._cache.clear()
        if self._fallback is not None:
            self._fallback.clear_cache()

    def _array_and_backdrop(self, picture: Picture | PictureReference, cache: bool) -> tuple[object, Colour]:
        if isinstance(picture, Picture) and picture.array is not None:
            return picture.array, picture.backdrop

        def _make():
            source = picture.resolve() if isinstance(picture, PictureReference) else picture
            if source.array is not None:
                return source.array, source.backdrop
            image, backdrop = source.image, source.backdrop
            rgba = image if image.mode == "RGBA" else image.convert("RGBA")
            if rgba.getchannel("A").getextrema()[0] == 255:
                return np.asarray(rgba), backdrop
            base = Image.new("RGBA", rgba.size, backdrop + (255,))
            base.alpha_composite(rgba)
            return np.asarray(base), backdrop

        return self._cached(picture, ("arr",), _make) if cache else _make()

    def _sample_with(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int], cache: bool) -> ImagePatch:
        if cv2 is None or np is None or self._fallback is not None:
            if self._fallback is None:
                self._fallback = PaddedLanczosSampler(self._max)
            return self._fallback.sample(picture, crop, frame_size) if cache else self._fallback.sample_uncached(picture, crop, frame_size)
        w, h = frame_size
        k = 1
        while k < MAX_REDUCE and crop.width / w >= 3 * k:
            k *= 2
        arr, backdrop = self._array_and_backdrop(picture, cache)
        if k > 1 and min(arr.shape[1] // k, arr.shape[0] // k) >= 1:
            make_red = lambda: cv2.resize(arr, (arr.shape[1] // k, arr.shape[0] // k), interpolation=cv2.INTER_AREA)
            arr = self._cached(picture, ("red", k), make_red) if cache else make_red()
        else:
            k = 1
        cw = crop.width / k
        ch = cw * h / w
        sx, sy = w / cw, h / ch
        matrix = np.array([[sx, 0.0, -(crop.left / k) * sx], [0.0, sy, -(crop.top / k) * sy]], dtype=np.float32)
        flags = cv2.INTER_CUBIC if self._fast else cv2.INTER_LANCZOS4
        res = cv2.warpAffine(arr, matrix, (w, h), flags=flags,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=backdrop + (255,))
        res[:, :, 3] = 255
        im = Image.fromarray(res, "RGBA")
        return ImagePatch(im, (0, 0), opaque=True, full_size=frame_size)

    def sample(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int]) -> ImagePatch:
        return self._sample_with(picture, crop, frame_size, cache=True)

    def sample_uncached(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int]) -> ImagePatch:
        return self._sample_with(picture, crop, frame_size, cache=False)


class CvLanczos4Sampler(CvCubicSampler):
    """OpenCV `warpAffine` with `cv2.INTER_LANCZOS4` interpolation and backdrop constant border.

    >>> CvLanczos4Sampler.interpolation_name
    'cv2.INTER_LANCZOS4'
    """

    interpolation_name = "cv2.INTER_LANCZOS4"
    _fast = False
