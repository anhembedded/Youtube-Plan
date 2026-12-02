"""The Pillow implementation of Canvas."""
from __future__ import annotations

from PIL import Image

from ..contracts.canvas import Canvas
from ..contracts.canvas_factory import CanvasFactory
from ..models.patch import ImagePatch
from ..models.types import Colour

__all__ = ["PillowCanvas", "PillowCanvasFactory"]


class PillowCanvas(Canvas):
    """The frame being built. It starts opaque, so compositing never leaves a hole.

    >>> c = PillowCanvas((4, 4), (10, 20, 30))
    >>> c.composite(Image.new("RGBA", (4, 4), (255, 255, 255, 128)))
    >>> c.image.getpixel((0, 0))
    (133, 138, 143, 255)
    >>> PillowCanvasFactory().create_clear((2, 2)).image.getpixel((0, 0))
    (0, 0, 0, 0)
    >>> c.paste(Image.new("RGB", (2, 2), (1, 2, 3)), (1, 1))
    >>> c.image.getpixel((1, 1))
    (1, 2, 3, 255)
    """

    def __init__(self, size: tuple[int, int], background: Colour = (0, 0, 0), clear: bool = False) -> None:
        self._image = Image.new("RGBA", size, background + (0 if clear else 255,))
        self._clear = clear

    @property
    def image(self) -> Image.Image:
        return self._image

    @property
    def size(self) -> tuple[int, int]:
        return self._image.size

    def fill(self, colour: Colour) -> None:
        self._image.paste(colour + (255,), (0, 0, *self._image.size))

    def replace(self, image: Image.Image) -> None:
        if image.size != self._image.size:
            raise ValueError(f"image size {image.size} differs from canvas size {self._image.size}")
        rgba = image.convert("RGBA")
        if not self._clear:
            rgba.putalpha(255)
        self._image.paste(rgba, (0, 0))

    def composite(self, layer: Image.Image | ImagePatch, opacity: float = 1.0) -> None:
        if opacity <= 0.0:
            return
        if isinstance(layer, ImagePatch):
            if layer.full_size is not None and layer.full_size != self._image.size:
                raise ValueError(f"layer size {layer.full_size} differs from canvas size {self._image.size}")
            layer.composite_onto(self._image, opacity)
            return
        if layer.size != self._image.size:
            raise ValueError(f"layer size {layer.size} differs from canvas size {self._image.size}")
        if opacity < 1.0:
            box = layer.getbbox()
            if box is None:
                return
            sub = layer.crop(box)
            sub.putalpha(sub.getchannel("A").point(lambda v: round(v * max(0.0, opacity))))
            self._image.alpha_composite(sub, box[:2])
            return
        self._image.alpha_composite(layer)

    def paste(self, image: Image.Image | ImagePatch, origin: tuple[int, int] | None = None) -> None:
        if isinstance(image, ImagePatch):
            pos = origin if origin is not None else image.position
            if not all(type(v) is int for v in pos):
                raise ValueError("paste needs an integer origin: a float would be rounded and break sub-pixel exactness")
            if image.opaque or image.image.mode == "RGB":
                self._paste_patch_opaque(image, pos)
                return
            rgba = image.image.convert("RGBA")
            if rgba.getchannel("A").getextrema()[0] < 255:
                raise ValueError("paste needs an opaque image (alpha 255 everywhere): a translucent one would leave a hole in the canvas; composite it instead")
            self._paste_patch_opaque(image, pos)
            return

        if origin is None:
            raise ValueError("paste needs an integer origin")
        if not all(type(v) is int for v in origin):
            raise ValueError("paste needs an integer origin: a float would be rounded and break sub-pixel exactness")
        if image.mode == "RGB":
            self._image.paste(image, origin)
            return
        rgba = image.convert("RGBA")
        if rgba.getchannel("A").getextrema()[0] < 255:
            raise ValueError("paste needs an opaque image (alpha 255 everywhere): a translucent one would leave a hole in the canvas; composite it instead")
        self._image.paste(rgba, origin)

    def _paste_patch_opaque(self, patch: ImagePatch, pos: tuple[int, int]) -> None:
        tw, th = self._image.size
        pos_x, pos_y = pos
        dest_x, dest_y = max(0, pos_x), max(0, pos_y)
        src_x = max(0, -pos_x)
        src_y = max(0, -pos_y)
        sub_w = min(patch.width - src_x, tw - dest_x)
        sub_h = min(patch.height - src_y, th - dest_y)
        if sub_w > 0 and sub_h > 0:
            sub = patch.image if (src_x == 0 and src_y == 0 and sub_w == patch.width and sub_h == patch.height) else patch.image.crop((src_x, src_y, src_x + sub_w, src_y + sub_h))
            self._image.paste(sub, (dest_x, dest_y))


class PillowCanvasFactory(CanvasFactory):
    """Creates `PillowCanvas` surfaces (PRB-9, EPIC-016G).

    >>> PillowCanvasFactory().create((4, 4), (10, 20, 30)).image.getpixel((0, 0))
    (10, 20, 30, 255)
    """

    def create(self, size: tuple[int, int], background: Colour | None = None) -> Canvas:
        return PillowCanvas(size) if background is None else PillowCanvas(size, background)

    def create_clear(self, size: tuple[int, int]) -> Canvas:
        return PillowCanvas(size, (0, 0, 0), clear=True)
