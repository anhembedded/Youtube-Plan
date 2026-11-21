"""FX-27: rings that spread out from a point and fade, on any card or plate (VK-81)."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Colour, Ctx, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import fade

__all__ = ["SonarRings"]


class SonarRings(Overlay):
    """`rings` circles start at `center` (fractions of the frame) one after another and spread to `max_radius` (a fraction of the frame width) every `period` seconds, fading as
    they grow. It needs no picture and no camera, so it sits on a text card or a dark plate.

    >>> SonarRings((0.0, 5.0)).fx_id
    'FX-27'
    """
    fx_id, title = "FX-27", "Sonar rings"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, span: Span | tuple[float, float], center: tuple[float, float] = (0.5, 0.5), rings: int = 3, period: float = 2.6, max_radius: float = 0.4,
                 colour: Colour | None = None, peak: float = 0.7, width: float = 5.0, edge: float = 0.6) -> None:
        if rings < 1:
            raise VidkitError(f"FX-27 `rings` is {rings}", fix="use at least one ring")
        if period <= 0 or max_radius <= 0:
            raise VidkitError(f"FX-27 `period` is {period} and `max_radius` is {max_radius}", fix="use a period in seconds and a radius above 0")
        if not 0.0 < peak <= 1.0:
            raise VidkitError(f"FX-27 `peak` must be in (0, 1], got {peak}", fix="use a peak between 0.05 and 1.0")
        self._span, self._center, self._rings, self._period = Span.from_value(span), (float(center[0]), float(center[1])), int(rings), float(period)
        self._max, self._colour, self._peak, self._width, self._edge = float(max_radius), colour, float(peak), float(width), edge

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def ring_state(self, t: float) -> list[tuple[float, float]]:
        """`(radius, strength)` of each ring at scene second `t`: the radius as a fraction of the frame width, the strength 0..1 (the span's fade included)."""
        a = self.amount(t)
        if a <= 0:
            return []
        out = []
        for i in range(self._rings):
            phase = ((t - self._span[0]) / self._period + i / self._rings) % 1.0
            out.append((phase * self._max, self._peak * a * (1.0 - phase) ** 1.5))
        return out

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        state = self.ring_state(t)
        if not state:
            return
        w, h = canvas.size
        k, col = w / ctx.theme.reference_width, self._colour or ctx.theme.accent
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        draw, cx, cy = ImageDraw.Draw(layer), w * self._center[0], h * self._center[1]
        for radius, strength in state:
            r = radius * w
            if r >= 1.0 and strength > 0:
                draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col + (round(255 * strength),), width=max(1, round(self._width * k)))
        canvas.composite(layer)
