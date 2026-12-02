"""ParallaxLayer: 2.5D depth-layered motion from pre-cut RGBA Picture layers (VK-120)."""
from __future__ import annotations

import math
from PIL import Image

from vidkit.core import Canvas, Ctx, Picture, Rect, Span, VidkitError
from vidkit.scene import Layer, LayerKind

from ..contracts.parallax_policy import ParallaxPolicy

__all__ = ["DriftParallaxPolicy", "ParallaxLayer"]


class DriftParallaxPolicy(ParallaxPolicy):
    """Smooth horizontal/vertical drift scaled by dimensionless `depth` (`0.0..2.0`).

    >>> DriftParallaxPolicy().shift(1.0, 2.0, Span(0.0, 2.0), 40.0)
    (40.0, 0.0)
    """

    def shift(self, depth: float, t: float, span: Span, amplitude_px: float = 40.0) -> tuple[float, float]:
        dur = max(0.001, span.end - span.start)
        u = max(0.0, min(1.0, (t - span.start) / dur))
        return round(amplitude_px * depth * u, 2), 0.0


class ParallaxLayer(Layer):
    """Composites `(Picture, depth)` layers with `ParallaxPolicy` and emits `motion_samples`.

    >>> ParallaxLayer.kind.fget.__name__
    'kind'
    """

    def __init__(self, depth_layers: tuple[tuple[Picture, float], ...], span: Span,
                 source: str, amplitude_px: float = 40.0, policy: ParallaxPolicy | None = None) -> None:
        if len(depth_layers) < 2:
            raise VidkitError("ParallaxLayer needs at least 2 depth layers", fix="supply at least background and foreground pictures")
        for _pic, d in depth_layers:
            if d < 0.0:
                raise VidkitError(f"depth must be >= 0, got {d}", fix="use depth >= 0.0")
        self._layers, self._span, self._source = depth_layers, span, source
        self._amp = amplitude_px
        self._policy = policy or DriftParallaxPolicy()

    @property
    def kind(self) -> LayerKind: return LayerKind.IMAGE
    @property
    def span(self) -> Span: return self._span
    @property
    def source(self) -> str: return self._source
    @property
    def text(self) -> str: return ""
    @property
    def moving(self) -> bool: return True

    def motion_samples(self, times: tuple[float, ...], ctx: Ctx) -> tuple[tuple[float, float, float, float, bool], ...]:
        max_d = max(d for _p, d in self._layers)
        out, prev = [], None
        for t in times:
            dx, dy = self._policy.shift(max_d, t, self._span, self._amp)
            spd = 0.0 if prev is None or math.isclose(t, prev[0]) else math.hypot(dx - prev[1], dy - prev[2]) / abs(t - prev[0])
            out.append((t, dx, dy, round(spd, 2), spd > 120.0))
            prev = (t, dx, dy)
        return tuple(out)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return Rect(0, 0, size[0], size[1])

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        for pic, depth in self._layers:
            dx, dy = self._policy.shift(depth, t, self._span, self._amp)
            img = pic.image.convert("RGBA").resize(canvas.size, Image.Resampling.BILINEAR)
            shifted = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            shifted.paste(img, (round(dx), round(dy)))
            canvas.composite(shifted)
