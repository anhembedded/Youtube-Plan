"""A picture fitted into the frame on its own backdrop colour, with a motion (VK-04, VK-07)."""
from __future__ import annotations

from collections import OrderedDict

from vidkit.core import Affine, Canvas, Crop, Ctx, ImageSampler, Picture, Rect, Span
from vidkit.scene import Layer, LayerKind

from .drawing import warp_in
from .ink_cache import cached_layer
from ..contracts.motion import Motion
from .micro_push import MicroPush

__all__ = ["ImageLayer"]


class ImageLayer(Layer):
    """The padding around the picture takes the picture's own backdrop colour. It paints the whole canvas, so it must be the bottom layer. With a `sampler` the frame is drawn
    by that sampler (the accelerated one of the build, VK-04) from the crop that holds the fitted, zoomed picture; without one the picture is warped with Pillow (the old path).

    >>> from PIL import Image
    >>> from vidkit.core import PillowCanvas, Theme
    >>> pic = Picture(Image.new("RGBA", (8, 4), (200, 0, 0, 255)), (9, 8, 7))
    >>> layer = ImageLayer(pic, (0.0, 2.0), "The Met")
    >>> canvas = PillowCanvas((16, 16))
    >>> layer.draw(canvas, 0.0, Ctx(Theme(), None, None, None))
    >>> (canvas.image.getpixel((0, 0)), canvas.image.getpixel((8, 8)))
    ((9, 8, 7, 255), (200, 0, 0, 255))
    """
    kind = LayerKind.IMAGE
    text = ""

    def __init__(self, picture: Picture, span: Span | tuple[float, float], source: str, motion: Motion | None = None,
                 sampler: ImageSampler | None = None, transparent: bool = False, subjects: tuple[Rect, ...] = ()) -> None:
        self._subjects = tuple(subjects)
        self._picture, self._span, self._source, self._sampler = picture, Span.from_value(span), source, sampler
        self._motion = motion if motion is not None else MicroPush()
        self._transparent = bool(transparent)
        self._still: OrderedDict = OrderedDict()      # the warped picture of a still overlay, by frame size and scale (EPIC-052A)

    @property
    def moving(self) -> bool:
        return self._motion.moving

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def picture(self) -> Picture:
        return self._picture

    def protected_regions(self, t: float, size: tuple[int, int]) -> tuple[Rect, ...]:
        """The `subjects` the scene file declares for this picture (pixels of the picture), mapped to the frame as `draw` fits and zooms it.

        >>> from PIL import Image
        >>> pic = Picture(Image.new("RGBA", (8, 4), (0, 0, 0, 255)), (0, 0, 0))
        >>> ImageLayer(pic, (0.0, 2.0), "x", subjects=(Rect(0, 0, 8, 4),)).protected_regions(0.0, (16, 16))[0]
        Rect(x0=0.0, y0=4.0, x1=16.0, y1=12.0)
        """
        w, h = size
        iw, ih = self._picture.image.size
        s = min(w / iw, h / ih) * self._motion.scale_at(t - self._span[0])
        return tuple(Rect((r.x0 - iw / 2) * s + w / 2, (r.y0 - ih / 2) * s + h / 2, (r.x1 - iw / 2) * s + w / 2, (r.y1 - ih / 2) * s + h / 2) for r in self._subjects)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        iw, ih = self._picture.image.size
        s = min(w / iw, h / ih) * self._motion.scale_at(t - self._span[0])
        if self._sampler is not None and not self._transparent:
            cw = w / s
            canvas.paste(self._sampler.sample(self._picture, Crop(iw / 2 - cw / 2, ih / 2 - cw * h / w / 2, cw), (w, h)), (0, 0))
            return
        to_frame = (Affine.translate(-iw / 2, -ih / 2).then(Affine.scale(s)).then(Affine.translate(w / 2, h / 2)))
        if not self._transparent:
            canvas.fill(self._picture.backdrop)
        warp = lambda: warp_in(ctx, to_frame, self._picture.image, (w, h))
        canvas.composite(warp() if self.moving else cached_layer(self._still, ((w, h), s), (ctx.theme, ctx.warper), warp, limit=2))

    def __scene_cache_fingerprint__(self) -> dict:
        """What the layer is made of, without the warped picture it keeps while it draws (so the key of a scene is the same before and after it is drawn)."""
        return {key: value for key, value in vars(self).items() if key != "_still"}

    def clear_cache(self) -> None:
        """Clears transient sampler cache if attached (PRB-5, EPIC-016F)."""
        self._still.clear()
        if self._sampler is not None:
            self._sampler.clear_cache()
