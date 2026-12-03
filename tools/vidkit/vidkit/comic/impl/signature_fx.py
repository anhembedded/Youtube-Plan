"""Pure comic signature FX layers (`SpeedLines`, `ImpactFrame`, `ColorShift`, `DeadpanHold`) (VK-159)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Colour, Ctx, Rect, Span
from vidkit.scene import LayerKind

from ..contracts import ComicFxEffect
from ..models import ComicMotionTag

__all__ = ["ColorShiftLayer", "DeadpanHoldLayer", "ImpactFrameLayer", "SpeedLinesLayer"]


class SpeedLinesLayer(ComicFxEffect):
    """Radial comic speed lines around `center_ratio` (disruptive outside speech spans).

    >>> from vidkit.core import Span
    >>> SpeedLinesLayer(Span(0.0, 1.0)).comic_tag().disruptive
    True
    """

    def __init__(self, span: Span, center_ratio: tuple[float, float] = (0.5, 0.5), count: int = 24, colour: Colour = (255, 250, 235)) -> None:
        self._span, self._center, self._count, self._colour = span, center_ratio, count, colour

    @property
    def kind(self) -> LayerKind:
        return LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return ""

    def comic_tag(self) -> ComicMotionTag:
        return ComicMotionTag(role="comic_fx", disruptive=True)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return Rect(0.0, 0.0, float(size[0]), float(size[1])) if self.active(t) else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        w, h = canvas.size
        cx, cy = self._center[0] * w, self._center[1] * h
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(overlay)
        r_in, r_out = 0.28 * min(w, h), 0.9 * max(w, h)
        for i in range(self._count):
            ang = 2.0 * math.pi * i / max(1, self._count)
            d.line([(cx + r_in * math.cos(ang), cy + r_in * math.sin(ang)), (cx + r_out * math.cos(ang), cy + r_out * math.sin(ang))],
                   fill=(*self._colour, 200), width=max(1, round(0.003 * min(w, h))))
        canvas.composite(overlay)


class ImpactFrameLayer(ComicFxEffect):
    """Short high-contrast comic flash at impact onset (disruptive).

    >>> from vidkit.core import Span
    >>> ImpactFrameLayer(Span(0.0, 0.2)).comic_tag().disruptive
    True
    """

    def __init__(self, span: Span, flash_colour: Colour = (255, 245, 210), opacity: float = 0.55) -> None:
        self._span, self._colour, self._opacity = span, flash_colour, opacity

    @property
    def kind(self) -> LayerKind:
        return LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return ""

    def comic_tag(self) -> ComicMotionTag:
        return ComicMotionTag(role="comic_fx", disruptive=True)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return Rect(0.0, 0.0, float(size[0]), float(size[1])) if self.active(t) else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        u = max(0.0, min(1.0, (t - self._span.start) / max(1e-6, self._span.duration)))
        alpha = round(255 * self._opacity * (1.0 - u))
        if alpha > 0:
            canvas.composite(Image.new("RGBA", canvas.size, (*self._colour, alpha)))


class ColorShiftLayer(ComicFxEffect):
    """Full-frame emotional tint wash (e.g. embarrassment pink wash).

    >>> from vidkit.core import Span
    >>> ColorShiftLayer(Span(0.0, 1.0)).comic_tag().role
    'comic_fx'
    """

    def __init__(self, span: Span, tint_colour: Colour = (255, 160, 190), opacity: float = 0.28, disruptive: bool = True) -> None:
        self._span, self._colour, self._opacity, self._disruptive = span, tint_colour, opacity, disruptive

    @property
    def kind(self) -> LayerKind:
        return LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return ""

    def comic_tag(self) -> ComicMotionTag:
        return ComicMotionTag(role="comic_fx", disruptive=self._disruptive)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return Rect(0.0, 0.0, float(size[0]), float(size[1])) if self.active(t) else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        alpha = max(0, min(255, round(255 * self._opacity)))
        canvas.composite(Image.new("RGBA", canvas.size, (*self._colour, alpha)))


class DeadpanHoldLayer(ComicFxEffect):
    """Marks a silent deadpan hold interval for `SplitAttentionRule` (`CH-6`, non-drawing).

    >>> from vidkit.core import Span
    >>> DeadpanHoldLayer(Span(0.0, 1.0), min_silence_seconds=1.0).comic_tag().role
    'deadpan_hold'
    """

    def __init__(self, span: Span, min_silence_seconds: float = 1.0) -> None:
        self._span, self._min_silence = span, min_silence_seconds

    @property
    def kind(self) -> LayerKind:
        return LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return ""

    def comic_tag(self) -> ComicMotionTag:
        return ComicMotionTag(role="deadpan_hold", disruptive=False, min_silence_seconds=self._min_silence)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        return None
