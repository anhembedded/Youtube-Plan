"""The Pillow implementation of Canvas."""
from __future__ import annotations

from PIL import Image

from ..contracts.canvas import Canvas
from ..models.types import Colour

__all__ = ["PillowCanvas"]


class PillowCanvas(Canvas):
    """The frame being built. It starts opaque, so compositing never leaves a hole.

    >>> c = PillowCanvas((4, 4), (10, 20, 30))
    >>> c.composite(Image.new("RGBA", (4, 4), (255, 255, 255, 128)))
    >>> c.image.getpixel((0, 0))
    (133, 138, 143, 255)
    >>> c.paste(Image.new("RGB", (2, 2), (1, 2, 3)), (1, 1))
    >>> c.image.getpixel((1, 1))
    (1, 2, 3, 255)
    """

    def __init__(self, size: tuple[int, int], background: Colour = (0, 0, 0)) -> None:
        self._image = Image.new("RGBA", size, background + (255,))

    @property
    def image(self) -> Image.Image:
        return self._image

    @property
    def size(self) -> tuple[int, int]:
        return self._image.size

    def fill(self, colour: Colour) -> None:
        self._image.paste(colour + (255,), (0, 0, *self._image.size))

    def composite(self, layer: Image.Image, opacity: float = 1.0) -> None:
        if layer.size != self._image.size:
            raise ValueError(f"layer size {layer.size} differs from canvas size {self._image.size}")
        if opacity <= 0.0:
            return
        if hasattr(layer, "_patch"):
            if layer._patch is None:
                return
            sub, xy = layer._patch
            if opacity < 1.0:
                sub = sub.copy()
                sub.putalpha(sub.getchannel("A").point(lambda v: round(v * max(0.0, opacity))))
            self._image.alpha_composite(sub, xy)
            return
        if opacity < 1.0:
            box = layer.getbbox()
            if box is None:
                return
            sub = layer.crop(box)
            sub.putalpha(sub.getchannel("A").point(lambda v: round(v * max(0.0, opacity))))
            self._image.alpha_composite(sub, box[:2])
            return
        self._image.alpha_composite(layer)

    def paste(self, image: Image.Image, origin: tuple[int, int]) -> None:
        if not all(type(v) is int for v in origin):
            raise ValueError("paste needs an integer origin: a float would be rounded and break sub-pixel exactness")
        if getattr(image, "_opaque", False) or image.mode == "RGB":
            self._image.paste(image, origin)
            return
        rgba = image.convert("RGBA")
        if rgba.getchannel("A").getextrema()[0] < 255:
            raise ValueError("paste needs an opaque image (alpha 255 everywhere): a translucent one would leave a hole in the canvas; composite it instead")
        self._image.paste(rgba, origin)
