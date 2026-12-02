"""AnimatedLayer decorator: applies LayerMotion to any Layer (VK-114)."""
from __future__ import annotations

import math
from PIL import Image

from vidkit.core import Canvas, Ctx, Rect, Span

from ..contracts.layer import Layer
from ..contracts.layer_motion import LayerMotion
from ..models.layer_kind import LayerKind

__all__ = ["AnimatedLayer"]


class AnimatedLayer(Layer):
    """Wraps any `Layer` and applies `(dx, dy, scale, opacity, rotate_deg)` from `LayerMotion`.

    >>> AnimatedLayer.transform_at.__name__
    'transform_at'
    """

    def __init__(self, inner: Layer, motion: LayerMotion, follows: str | None = None) -> None:
        self._inner, self._motion, self._follows = inner, motion, follows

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
        return True

    @property
    def motion(self) -> LayerMotion:
        """The motion applied to the inner layer (a follower's includes its parent's, VK-128)."""
        return self._motion

    @property
    def detail(self) -> str | None:
        """The named easings of the keyframes, for `--info` (VK-130); `None` when the motion uses only the default."""
        eases = getattr(self._motion, "eases", ())
        names = [type(e).__name__ for e in eases if e is not None]
        return None if not names else "ease " + ",".join(names)

    def detail_at(self, t: float) -> str | None:
        """`detail` plus whatever the wrapped layer reports at `t` (for example a drawn path share, VK-131)."""
        inner = getattr(self._inner, "detail_at", None)
        own = getattr(self._motion, "detail_at", None)
        parts = [p for p in (self.detail, own(t) if callable(own) else None, inner(t) if callable(inner) else None) if p]
        return "; ".join(parts) or None

    @property
    def follows(self) -> str | None:
        """The id of the parent layer this one follows, or `None` (VK-128)."""
        return self._follows

    @property
    def inner(self) -> Layer:
        """The wrapped layer."""
        return self._inner

    def transform_at(self, t: float) -> tuple[float, float, float, float, float] | None:
        """Return `(dx, dy, scale, opacity, rotate_deg)` at scene second `t`."""
        return self._motion.sample(t, self._inner.span)

    def motion_samples(self, times: tuple[float, ...], ctx: Ctx) -> tuple[tuple[float, float, float, float, bool], ...]:
        """Compute `(t, dx, dy, speed_px_s, blur_active)` samples for `video-motion`."""
        out = []
        prev = None
        for t in times:
            dx, dy, _sc, _op, _rot = self._motion.sample(t, self._inner.span)
            speed = 0.0 if prev is None or math.isclose(t, prev[0]) else math.hypot(dx - prev[1], dy - prev[2]) / abs(t - prev[0])
            out.append((t, dx, dy, round(speed, 2), speed > 120.0))
            prev = (t, dx, dy)
        return tuple(out)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        b = self._inner.bounds(t, ctx, size)
        if b is None:
            return None
        dx, dy, scale, _op, _rot = self._motion.sample(t, self._inner.span)
        cx, cy = (b.x0 + b.x1) / 2.0 + dx, (b.y0 + b.y1) / 2.0 + dy
        hw, hh = (b.x1 - b.x0) * scale / 2.0, (b.y1 - b.y0) * scale / 2.0
        return Rect(cx - hw, cy - hh, cx + hw, cy + hh)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        dx, dy, scale, opacity, rotate = self._motion.sample(t, self._inner.span)
        if opacity <= 0.0 or scale <= 0.0:
            return
        if ctx.canvas_factory is None:
            from ..models.errors import SceneError
            raise SceneError("AnimatedLayer requires ctx.canvas_factory", fix="set ctx.canvas_factory")
        off = ctx.canvas_factory.create(canvas.size, (0, 0, 0))
        self._inner.draw(off, t, ctx)
        img = off.image
        if not math.isclose(scale, 1.0):
            nw, nh = max(1, round(img.width * scale)), max(1, round(img.height * scale))
            scaled = img.resize((nw, nh), Image.Resampling.BILINEAR)
            frame = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            frame.paste(scaled, ((canvas.width - nw) // 2, (canvas.height - nh) // 2))
            img = frame
        if not math.isclose(rotate, 0.0):
            img = img.rotate(-rotate, resample=Image.Resampling.BILINEAR, expand=False)
        if not (math.isclose(dx, 0.0) and math.isclose(dy, 0.0)):
            shifted = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            shifted.paste(img, (round(dx), round(dy)))
            img = shifted
        canvas.composite(img, opacity=max(0.0, min(1.0, opacity)))
