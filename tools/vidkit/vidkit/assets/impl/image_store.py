"""Loads pictures and measures their backdrop colour (VK-07, VK-19)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

from vidkit.core import Picture
from vidkit.niche import ImageSource

from ..models.errors import AssetError, ImageTooLarge

__all__ = ["ImageStore"]


class ImageStore(ImageSource):
    """Backdrop colour is the mean of the four corner pixels (a skeleton choice, EPIC-009F refines it); a file over `max_bytes` is refused (no limit when `max_bytes` is None: a cap is the caller's rule, D-076).

    >>> ImageStore().load.__name__
    'load'
    """

    def __init__(self, max_bytes: int | None = None) -> None:
        self._max = max_bytes

    def _checked(self, path: Path) -> Path:
        path = Path(path)
        if not path.is_file():
            raise AssetError("image file not found", file=str(path), fix="check the --image path")
        if self._max is not None and path.stat().st_size > self._max:
            raise ImageTooLarge(f"image is {path.stat().st_size} bytes, over the {self._max} byte limit", file=str(path), fix="shrink the file")
        return path

    def size(self, path: Path) -> tuple[int, int]:
        path = self._checked(path)
        try:
            with Image.open(path) as im:
                return im.size
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            raise self._unreadable(path, exc) from exc

    @staticmethod
    def _unreadable(path: Path, error: Exception) -> AssetError:
        return AssetError(f"cannot read the image: {error}", file=str(path), fix="use a PNG or JPEG that opens in an image viewer")

    def load(self, path: Path) -> Picture:
        path = self._checked(path)
        try:
            with Image.open(path) as im:
                if im.mode == "RGBA":
                    # Pillow's convert("RGBA") copies even when already RGBA, doubling peak RAM.
                    im.load()
                    img = im
                else:
                    img = im.convert("RGBA")
        except (OSError, ValueError, Image.DecompressionBombError) as e:
            raise self._unreadable(path, e) from e
        w, h = img.size
        corners = [img.getpixel(p)[:3] for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
        return Picture(img, tuple(round(sum(c[i] for c in corners) / 4) for i in range(3)), path=str(path.name))
