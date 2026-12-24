"""Tone a white printed chart for a dark frame: night (ink to ivory on charcoal), dim, crop and cover (VK-72, EPIC-018H)."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Picture, VidkitError

from ..contracts.picture_tone import PictureTone

__all__ = ["ChartTone"]

MODES = ("night", "dim", "none")


class ChartTone(PictureTone):
    """`night` puts the printed ink in `ink` (ivory) on `glass` (charcoal), pixel for pixel, so no line or letter is redrawn or moved; `dim` multiplies the picture by `dim`
    (0 to 1); `none` only crops and covers. `crop` is `(x0, y0, x1, y1)` as fractions of the picture, applied first. `cover` is a list of such rectangles of the cropped picture
    painted with `glass`: it hides printed labels that are not part of the evidence, is listed in `covered` and is the owner's choice per picture, never a silent edit.

    >>> ChartTone("dim", dim=0.5).apply(Picture(Image.new("RGBA", (2, 2), (200, 200, 200, 255)), (200, 200, 200))).image.getpixel((0, 0))
    (100, 100, 100, 255)
    """

    def __init__(self, mode: str = "night", dim: float = 0.5, crop: Sequence[float] | None = None, cover: Sequence[Sequence[float]] = (),
                 glass: tuple[int, int, int] = (15, 18, 22), ink: tuple[int, int, int] = (224, 212, 186)) -> None:
        if mode not in MODES:
            raise VidkitError(f"unknown chart tone {mode!r}", fix="use 'night', 'dim' or 'none'")
        if not 0.0 <= dim <= 1.0:
            raise VidkitError(f"dim must be between 0 and 1, got {dim}", fix="use a value between 0.0 and 1.0")
        self._mode, self._dim, self._glass, self._ink = mode, dim, tuple(glass), tuple(ink)
        self._crop = tuple(float(v) for v in crop) if crop else None
        self._cover = tuple(tuple(float(v) for v in r) for r in cover)
        for r in ((self._crop,) if self._crop else ()) + self._cover:
            if len(r) != 4 or not (0.0 <= r[0] < r[2] <= 1.0 and 0.0 <= r[1] < r[3] <= 1.0):
                raise VidkitError(f"bad rectangle {r}", fix="write (x0, y0, x1, y1) as fractions of the picture, 0 <= x0 < x1 <= 1 and the same for y")

    @property
    def covered(self) -> tuple[tuple[float, float, float, float], ...]:
        """The rectangles (fractions of the cropped picture) that are painted over."""
        return self._cover

    def _tone(self, img: Image.Image) -> Image.Image:
        if self._mode == "dim":
            rgb = img.convert("RGB").point(lambda v: round(v * self._dim))
            return Image.merge("RGBA", (*rgb.split(), img.getchannel("A")))
        if self._mode == "night":
            lum = img.convert("L")
            dark, light = Image.new("RGB", img.size, self._glass), Image.new("RGB", img.size, self._ink)
            rgb = Image.composite(dark, light, lum)     # white paper takes the glass colour, black ink the ivory one, greys in between
            return Image.merge("RGBA", (*rgb.split(), img.getchannel("A")))
        return img

    def _crop_box(self, size: tuple[int, int]) -> tuple[int, int, int, int]:
        w, h = size
        if self._crop is None:
            return 0, 0, w, h
        x0, y0, x1, y1 = self._crop
        box = round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)
        if box[2] <= box[0] or box[3] <= box[1]:
            raise VidkitError("the crop rounds to an empty picture", fix="widen or heighten the crop")
        return box

    def output_size(self, size: tuple[int, int]) -> tuple[int, int]:
        x0, y0, x1, y1 = self._crop_box(size)
        result = x1 - x0, y1 - y0
        self._cover_boxes(result)
        return result

    def _cover_boxes(self, size: tuple[int, int]) -> tuple[tuple[int, int, int, int], ...]:
        w, h = size
        boxes = tuple((round(x0 * w), round(y0 * h), round(x1 * w) - 1, round(y1 * h) - 1)
                      for x0, y0, x1, y1 in self._cover)
        if any(x1 < x0 or y1 < y0 for x0, y0, x1, y1 in boxes):
            raise VidkitError("a cover rounds to an empty rectangle", fix="widen or heighten the cover")
        return boxes

    def apply(self, picture: Picture) -> Picture:
        img = picture.image.convert("RGBA")
        if self._crop:
            img = img.crop(self._crop_box(img.size))
        img = self._tone(img)
        d = ImageDraw.Draw(img)
        for box in self._cover_boxes(img.size):
            d.rectangle(box, fill=self._glass + (255,))
        w, h = img.size
        corners = [img.getpixel(p)[:3] for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
        return Picture(img, tuple(round(sum(c[i] for c in corners) / 4) for i in range(3)), path=picture.path)
