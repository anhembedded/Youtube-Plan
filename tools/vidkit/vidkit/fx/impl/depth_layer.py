"""DepthLayer: depth-of-field blur and a perspective tilt for any layer (VK-138, D-199 section 3.11)."""
from __future__ import annotations

import math

from PIL import Image, ImageFilter

from vidkit.core import Canvas, Ctx, ImagePatch, Rect, Span, VidkitError
from vidkit.scene import Layer, LayerKind

__all__ = ["DepthLayer", "MAX_TILT"]

MAX_TILT = 60.0   # degrees; past this the keystone folds over
BLUR_SCALE = 4    # the blur runs on a picture this many times smaller


class DepthLayer(Layer):
    """Draws `inner` on its own transparent canvas, blurs it by `blur_px` (at a quarter of the size, so it stays cheap), tilts it by `tilt_deg` degrees about the horizontal axis, and composites it.

    >>> DepthLayer.detail_at.__name__
    'detail_at'
    """

    def __init__(self, inner: Layer, blur_px: float, tilt_deg: float = 0.0, depth: float = 0.0, focus: float = 0.0) -> None:
        if blur_px < 0 or not -MAX_TILT <= tilt_deg <= MAX_TILT:
            raise VidkitError(f"depth blur {blur_px} px and tilt {tilt_deg} degrees are out of range", fix=f"use a blur of 0 or more pixels and a tilt between -{MAX_TILT:g} and {MAX_TILT:g} degrees")
        self._inner, self._blur, self._tilt, self._depth, self._focus = inner, blur_px, tilt_deg, depth, focus

    @property
    def kind(self) -> LayerKind:
        return self._inner.kind

    @property
    def span(self) -> Span:
        return self._inner.span

    @property
    def source(self) -> str:
        return self._inner.source

    @property
    def text(self) -> str:
        return self._inner.text

    @property
    def moving(self) -> bool:
        return self._inner.moving

    @property
    def follows(self) -> str | None:
        return getattr(self._inner, "follows", None)

    def transform_at(self, t: float):
        return self._inner.transform_at(t)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return self._inner.bounds(t, ctx, size)

    def detail_at(self, t: float) -> str | None:
        """For `--info`: the layer's depth, the focus depth, the blur radius and the tilt (VK-138), then whatever the wrapped layer reports."""
        inner = getattr(self._inner, "detail_at", None)
        own = f"depth {self._depth:g} focus {self._focus:g} blur {self._blur:.1f}px tilt {self._tilt:g}deg"
        return "; ".join(p for p in (own, inner(t) if callable(inner) else getattr(self._inner, "detail", None)) if p)

    @staticmethod
    def _keystone(img: Image.Image, tilt_deg: float) -> Image.Image:
        """Pinch the top edge (tilt > 0) or the bottom edge (tilt < 0) as a camera tilt would, with the Pillow PERSPECTIVE transform."""
        w, h = img.size
        pinch = math.sin(math.radians(abs(tilt_deg))) * 0.5 * w / 2.0
        top, bottom = (pinch, 0.0) if tilt_deg > 0 else (0.0, pinch)
        quad = (-top, 0, w + top, 0, w + bottom, h, -bottom, h)   # source corners NW, NE, SE, SW as seen by the target rectangle
        return img.transform(img.size, Image.QUAD, quad, Image.BILINEAR)

    def _blurred(self, img: Image.Image) -> Image.Image:
        """Blur at a quarter of the size (D-199 3.11)."""
        small = img.convert("RGBa").reduce(BLUR_SCALE).filter(ImageFilter.GaussianBlur(max(0.5, self._blur / BLUR_SCALE)))   # weighted by alpha: no dark fringe
        return small.resize(img.size, Image.BILINEAR).convert("RGBA")

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        off = ctx.canvas_factory.create_clear(canvas.size)
        self._inner.draw(off, t, ctx)
        img, origin = off.image, (0, 0)
        ink = img.getchannel("A").getbbox() if self._blur > 0.0 and not self._tilt else None
        if ink is not None:                     # blur only the part that holds what the layer drew, plus room for the blur to spread
            pad = round(self._blur * 3) + BLUR_SCALE
            box = (max(0, ink[0] - pad), max(0, ink[1] - pad), min(canvas.size[0], ink[2] + pad), min(canvas.size[1], ink[3] + pad))
            if box[2] > box[0] and box[3] > box[1]:
                canvas.composite(ImagePatch(self._blurred(img.crop(box)), box[:2]))
            return
        if self._blur > 0.0:
            img = self._blurred(img)
        if self._tilt:
            img = self._keystone(img, self._tilt)
        canvas.composite(img)
