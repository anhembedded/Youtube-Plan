"""A picture fitted into the frame on its own backdrop colour, with a motion (VK-04, VK-07)."""
from __future__ import annotations

from vidkit.core import Affine, Canvas, Ctx, Picture
from vidkit.scene import Layer

from ..contracts.motion import Motion
from .micro_push import MicroPush

__all__ = ["ImageLayer"]


class ImageLayer(Layer):
    """The padding around the picture takes the picture's own backdrop colour. It paints the whole canvas, so it must be the bottom layer.

    >>> from PIL import Image
    >>> from vidkit.core import PillowCanvas, Theme
    >>> pic = Picture(Image.new("RGBA", (8, 4), (200, 0, 0, 255)), (9, 8, 7))
    >>> layer = ImageLayer(pic, (0.0, 2.0), "The Met")
    >>> canvas = PillowCanvas((16, 16))
    >>> layer.draw(canvas, 0.0, Ctx(Theme(), None, None, None))
    >>> (canvas.image.getpixel((0, 0)), canvas.image.getpixel((8, 8)))
    ((9, 8, 7, 255), (200, 0, 0, 255))
    """
    kind = "image"
    text = ""

    def __init__(self, picture: Picture, span: tuple[float, float], source: str, motion: Motion | None = None) -> None:
        self._picture, self._span, self._source = picture, span, source
        self._motion = motion if motion is not None else MicroPush()

    @property
    def moving(self) -> bool:
        return self._motion.moving

    @property
    def span(self) -> tuple[float, float]:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        iw, ih = self._picture.image.size
        s = min(w / iw, h / ih) * self._motion.scale_at(t - self._span[0])
        to_frame = (Affine.translate(-iw / 2, -ih / 2).then(Affine.scale(s)).then(Affine.translate(w / 2, h / 2)))
        canvas.fill(self._picture.backdrop)
        canvas.composite(to_frame.warp(self._picture.image, (w, h)))
