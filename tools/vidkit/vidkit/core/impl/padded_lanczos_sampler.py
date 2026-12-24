"""Draws a crop of a picture into a frame, the way the old `_show` did, but with the same pixels for the same request every time."""
from __future__ import annotations

from collections import OrderedDict

from PIL import Image

from ..contracts.image_sampler import ImageSampler
from ..contracts.picture_reference import PictureReference
from ..models.camera import Crop
from ..models.patch import ImagePatch
from ..models.types import Colour, Picture

__all__ = ["PaddedLanczosSampler"]

MARGIN_STEP = 256          # the margin grows in steps of this many pixels
MAX_REDUCE = 8             # a wide view samples a copy shrunk by at most this factor


class PaddedLanczosSampler(ImageSampler):
    """LANCZOS `resize` with a float box (exact to a fraction of a pixel) from a copy of the picture laid on its backdrop colour and padded with
    a margin of that colour, so a view reaching past the picture does not shake and the frame colour equals the picture's backdrop (VK-07).

    The margin is the smallest multiple of 256 pixels that covers the request, so it depends on the request alone; the cache (per instance,
    at most `max_cached` copies) only saves time and never changes a pixel (VK-01).

    >>> pic = Picture(Image.new("RGBA", (40, 40), (200, 0, 0, 255)), (9, 8, 7))
    >>> frame = PaddedLanczosSampler().sample(pic, Crop(-20, -20, 80), (40, 40))
    >>> (frame.getpixel((0, 0)), frame.getpixel((20, 20)))
    ((9, 8, 7, 255), (200, 0, 0, 255))
    """

    def __init__(self, max_cached: int = 16) -> None:
        if max_cached < 1:
            raise ValueError("the sampler cache must hold at least one copy")
        self._max = max_cached
        self._cache: OrderedDict[tuple, tuple[Picture | PictureReference, Image.Image | tuple[Image.Image, Colour]]] = OrderedDict()

    def _cached(self, picture: Picture | PictureReference, key: tuple, make):
        full = (id(picture),) + key
        hit = self._cache.get(full)
        if hit is not None and hit[0] is picture:
            self._cache.move_to_end(full)
            return hit[1]
        image = make()
        self._cache[full] = (picture, image)
        while len(self._cache) > self._max:
            self._cache.popitem(last=False)
        return image

    def clear_cache(self) -> None:
        """Clears transient sampler cached images."""
        self._cache.clear()

    @staticmethod
    def _flat(picture: Picture | PictureReference) -> tuple[Image.Image, Colour]:
        source = picture.resolve() if isinstance(picture, PictureReference) else picture
        image, backdrop = source.image, source.backdrop
        if image.mode == "RGB":
            return image, backdrop
        if image.mode == "RGBA" and image.getchannel("A").getextrema()[0] == 255:
            return image.convert("RGB"), backdrop
        base = Image.new("RGB", image.size, backdrop)
        rgba = image.convert("RGBA")
        base.paste(rgba, (0, 0), rgba)
        return base, backdrop

    def _sample_with(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int], cache: bool) -> ImagePatch:
        w, h = frame_size
        k = 1
        while k < MAX_REDUCE and crop.width / w >= 3 * k:
            k *= 2
        flat, backdrop = self._cached(picture, ("flat",), lambda: self._flat(picture)) if cache else self._flat(picture)
        base = (self._cached(picture, ("reduced", k), lambda: flat.reduce(k)) if cache else flat.reduce(k)) if k > 1 else flat
        left, top, cw = crop.left / k, crop.top / k, crop.width / k
        ch = cw * h / w
        bw, bh = base.size
        px, py = max(0.0, -left, left + cw - bw), max(0.0, -top, top + ch - bh)
        if px > 0 or py > 0:
            mx, my = int(px // MARGIN_STEP + 1) * MARGIN_STEP, int(py // MARGIN_STEP + 1) * MARGIN_STEP
            base = self._cached(picture, ("padded", k, mx, my), lambda: self._pad(base, backdrop, mx, my)) if cache else self._pad(base, backdrop, mx, my)
            left, top = left + mx, top + my
        im = base.resize((w, h), Image.Resampling.LANCZOS, box=(left, top, left + cw, top + ch))
        return ImagePatch(im, (0, 0), opaque=True, full_size=frame_size)

    def sample(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int]) -> ImagePatch:
        return self._sample_with(picture, crop, frame_size, cache=True)

    def sample_uncached(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int]) -> ImagePatch:
        return self._sample_with(picture, crop, frame_size, cache=False)

    @staticmethod
    def _pad(base: Image.Image, colour, mx: int, my: int) -> Image.Image:
        big = Image.new("RGB", (base.width + 2 * mx, base.height + 2 * my), colour)
        big.paste(base, (mx, my))
        return big
