"""A view of one vertical strip of a canvas: what is drawn on the view lands on that strip of the real canvas."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Canvas, Colour, ImagePatch

__all__ = ["ColumnCanvas"]


class ColumnCanvas(Canvas):
    """The strip `x0` to `x0 + width` of `parent`, seen as a canvas of its own with the parent's height. Compositing and pasting are forwarded to the parent shifted by `x0`.

    >>> from vidkit.core import PillowCanvas
    >>> parent = PillowCanvas((8, 4), (0, 0, 0))
    >>> ColumnCanvas(parent, 4, 4).size
    (4, 4)
    """

    def __init__(self, parent: Canvas, x0: int, width: int) -> None:
        self._parent, self._x0, self._width = parent, x0, width

    @property
    def image(self) -> Image.Image:
        return self._parent.image.crop((self._x0, 0, self._x0 + self._width, self._parent.size[1]))

    @property
    def size(self) -> tuple[int, int]:
        return (self._width, self._parent.size[1])

    def fill(self, colour: Colour) -> None:
        self._parent.paste(Image.new("RGB", self.size, colour), (self._x0, 0))

    def _shifted(self, layer: Image.Image | ImagePatch) -> ImagePatch:
        if isinstance(layer, ImagePatch):
            if layer.full_size is not None and layer.full_size != self.size:
                raise ValueError(f"layer size {layer.full_size} differs from canvas size {self.size}")
            return self._clipped(layer)
        if layer.size != self.size:
            raise ValueError(f"layer size {layer.size} differs from canvas size {self.size}")
        return ImagePatch(layer, (self._x0, 0), layer.mode == "RGB", None, self._parent.size)

    def _clipped(self, patch: ImagePatch) -> ImagePatch:
        """The part of `patch` that lies inside the strip, placed on the parent: what falls outside the column is cut off."""
        px, py = patch.position
        left, right = max(0, -px), min(patch.width, self._width - px)
        if left >= right:
            return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, self._parent.size)
        if (left, right) == (0, patch.width):
            return ImagePatch(patch.image, (px + self._x0, py), patch.opaque, patch.ink_bounds, self._parent.size)
        return ImagePatch(patch.image.crop((left, 0, right, patch.height)), (px + left + self._x0, py), patch.opaque, None, self._parent.size)

    def replace(self, image: Image.Image) -> None:
        self._parent.paste(image.convert("RGB"), (self._x0, 0))

    def composite(self, layer: Image.Image | ImagePatch, opacity: float = 1.0) -> None:
        self._parent.composite(self._shifted(layer), opacity)

    def paste(self, image: Image.Image | ImagePatch, origin: tuple[int, int] | None = None) -> None:
        if isinstance(image, ImagePatch):
            self._parent.paste(self._shifted(image))
        else:
            x, y = origin or (0, 0)
            self._parent.paste(image, (x + self._x0, y))
