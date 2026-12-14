"""Manga emotional FX layers (`RadialFocusLines`, `ImpactBurst`, `VerticalGloomLines`, `DirectionalSpeedLines`) (VK-171, PRO-014)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Colour, Ctx, Rect, Span
from vidkit.scene import LayerKind

from ..contracts import ComicFxEffect
from ..models import ComicMotionTag

__all__ = [
    "DirectionalSpeedLinesLayer",
    "ImpactBurstLayer",
    "RadialFocusLinesLayer",
    "VerticalGloomLinesLayer",
]


def _fade_envelope(span: Span, t: float, opacity: float, fade_in: float, fade_out: float) -> float:
    t_rel = t - span.start
    rem = span.end - t
    gain = 1.0
    if fade_in > 0:
        gain = min(gain, max(0.0, t_rel / fade_in))
    if fade_out > 0:
        gain = min(gain, max(0.0, rem / fade_out))
    return max(0.0, min(1.0, opacity * gain))


def _draw_tapered_stroke(
    d: ImageDraw.ImageDraw,
    p0: tuple[float, float],
    p1: tuple[float, float],
    w0: float,
    w1: float,
    fill: tuple[int, int, int, int],
) -> None:
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = math.hypot(dx, dy)
    if length < 1e-3:
        return
    nx, ny = -dy / length, dx / length
    poly = [
        (p0[0] + nx * w0 * 0.5, p0[1] + ny * w0 * 0.5),
        (p1[0] + nx * w1 * 0.5, p1[1] + ny * w1 * 0.5),
        (p1[0] - nx * w1 * 0.5, p1[1] - ny * w1 * 0.5),
        (p0[0] - nx * w0 * 0.5, p0[1] - ny * w0 * 0.5),
    ]
    d.polygon(poly, fill=fill)


def _draw_radial_rays(
    canvas: Canvas,
    center: tuple[float, float],
    count: int,
    colour: Colour,
    alpha: int,
    r_in_ratio: float,
    r_out_ratio: float,
    taper: bool,
    outer_width_ratio: float,
) -> None:
    if alpha <= 0:
        return
    w, h = canvas.size
    cx, cy = center[0] * w, center[1] * h
    r_in, r_out = r_in_ratio * min(w, h), r_out_ratio * max(w, h)
    w_outer = max(1.5, outer_width_ratio * min(w, h))
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    fill = (*colour, alpha)
    for i in range(max(1, count)):
        base_ang = 2.0 * math.pi * i / max(1, count)
        # Deterministic organic jitter: avoid sterile 0/90/180/270 CAD-grid alignment
        jitter = (((i * 37) % 11) - 5) * 0.012
        ang = base_ang + jitter
        r_var = r_in * (0.86 + 0.42 * ((i * 17) % 7) / 6.0)
        w_var = w_outer * (0.65 + 0.70 * ((i * 23) % 5) / 4.0)
        p0 = (cx + r_var * math.cos(ang), cy + r_var * math.sin(ang))
        p1 = (cx + r_out * math.cos(ang), cy + r_out * math.sin(ang))
        if taper:
            _draw_tapered_stroke(d, p0, p1, max(0.4, w_var * 0.12), w_var, fill)
        else:
            d.line([p0, p1], fill=fill, width=max(1, round(w_var)))
    canvas.composite(overlay)


class RadialFocusLinesLayer(ComicFxEffect):
    """Tapered radial focus lines around `center_ratio` with fade envelope (`VK-171`, `PRO-014`).

    >>> from vidkit.core import Span
    >>> RadialFocusLinesLayer(Span(0.0, 1.0), opacity=0.25).comic_tag().disruptive
    False
    """

    def __init__(
        self,
        span: Span,
        center_ratio: tuple[float, float] = (0.5, 0.5),
        count: int = 28,
        colour: Colour = (255, 250, 235),
        inner_radius_ratio: float = 0.18,
        outer_radius_ratio: float = 0.85,
        opacity: float = 0.65,
        taper: bool = True,
        fade_in_seconds: float = 0.15,
        fade_out_seconds: float = 0.25,
        disruptive: bool | None = None,
    ) -> None:
        self._span, self._center, self._count, self._colour = span, center_ratio, count, colour
        self._r_in, self._r_out, self._opacity, self._taper = inner_radius_ratio, outer_radius_ratio, opacity, taper
        self._fade_in, self._fade_out = fade_in_seconds, fade_out_seconds
        self._disruptive = (opacity > 0.35) if disruptive is None else disruptive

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
        alpha = round(255 * _fade_envelope(self._span, t, self._opacity, self._fade_in, self._fade_out))
        _draw_radial_rays(canvas, self._center, self._count, self._colour, alpha, self._r_in, self._r_out, self._taper, 0.005)


class ImpactBurstLayer(ComicFxEffect):
    """High-density tapered central burst for comic shock or punchline (`VK-171`, `PRO-014`).

    >>> from vidkit.core import Span
    >>> ImpactBurstLayer(Span(0.0, 0.6)).comic_tag().disruptive
    True
    """

    def __init__(
        self,
        span: Span,
        center_ratio: tuple[float, float] = (0.5, 0.5),
        count: int = 44,
        colour: Colour = (255, 245, 210),
        inner_radius_ratio: float = 0.12,
        outer_radius_ratio: float = 0.95,
        opacity: float = 0.85,
        taper: bool = True,
        fade_in_seconds: float = 0.05,
        fade_out_seconds: float = 0.18,
        disruptive: bool = True,
    ) -> None:
        self._span, self._center, self._count, self._colour = span, center_ratio, count, colour
        self._r_in, self._r_out, self._opacity, self._taper = inner_radius_ratio, outer_radius_ratio, opacity, taper
        self._fade_in, self._fade_out, self._disruptive = fade_in_seconds, fade_out_seconds, disruptive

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
        alpha = round(255 * _fade_envelope(self._span, t, self._opacity, self._fade_in, self._fade_out))
        _draw_radial_rays(canvas, self._center, self._count, self._colour, alpha, self._r_in, self._r_out, self._taper, 0.008)


class VerticalGloomLinesLayer(ComicFxEffect):
    """Hanging vertical manga gloom lines inside `region_ratio` (`VK-171`, `PRO-014`).

    >>> from vidkit.core import Span
    >>> VerticalGloomLinesLayer(Span(0.0, 1.0), opacity=0.3).comic_tag().disruptive
    False
    """

    def __init__(
        self,
        span: Span,
        region_ratio: tuple[float, float, float, float] = (0.0, 0.0, 1.0, 0.55),
        count: int = 18,
        colour: Colour = (48, 56, 78),
        opacity: float = 0.45,
        drift_ratio: float = 0.04,
        fade_in_seconds: float = 0.2,
        fade_out_seconds: float = 0.2,
        disruptive: bool | None = None,
    ) -> None:
        self._span, self._region, self._count, self._colour = span, region_ratio, count, colour
        self._opacity, self._drift = opacity, drift_ratio
        self._fade_in, self._fade_out = fade_in_seconds, fade_out_seconds
        self._disruptive = (opacity > 0.35) if disruptive is None else disruptive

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
        alpha = round(255 * _fade_envelope(self._span, t, self._opacity, self._fade_in, self._fade_out))
        if alpha <= 0:
            return
        w, h = canvas.size
        x0, y0, x1, y1 = self._region[0] * w, self._region[1] * h, self._region[2] * w, self._region[3] * h
        drift = ((t - self._span.start) / max(1e-6, self._span.duration)) * self._drift * h
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(overlay)
        stroke_w = max(1.5, 0.004 * min(w, h))
        for i in range(max(1, self._count)):
            fx = (i + 0.5) / max(1, self._count)
            x = x0 + (x1 - x0) * fx
            mod = 0.72 + 0.28 * ((i * 7) % 5) / 4.0
            y_end = min(float(h), y0 + (y1 - y0) * mod + drift)
            _draw_tapered_stroke(d, (x, y0), (x, y_end), stroke_w, max(0.5, stroke_w * 0.25), (*self._colour, alpha))
        canvas.composite(overlay)


class DirectionalSpeedLinesLayer(ComicFxEffect):
    """Parallel angled manga motion lines along `angle_deg` (`VK-171`, `PRO-014`).

    >>> from vidkit.core import Span
    >>> DirectionalSpeedLinesLayer(Span(0.0, 1.0)).comic_tag().disruptive
    True
    """

    def __init__(
        self,
        span: Span,
        angle_deg: float = 165.0,
        count: int = 24,
        colour: Colour = (255, 250, 235),
        opacity: float = 0.70,
        taper: bool = True,
        scroll_speed_ratio: float = 0.35,
        fade_in_seconds: float = 0.1,
        fade_out_seconds: float = 0.15,
        disruptive: bool = True,
    ) -> None:
        self._span, self._angle, self._count, self._colour = span, angle_deg, count, colour
        self._opacity, self._taper, self._scroll = opacity, taper, scroll_speed_ratio
        self._fade_in, self._fade_out, self._disruptive = fade_in_seconds, fade_out_seconds, disruptive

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
        alpha = round(255 * _fade_envelope(self._span, t, self._opacity, self._fade_in, self._fade_out))
        if alpha <= 0:
            return
        w, h = canvas.size
        rad = math.radians(self._angle)
        ux, uy = math.cos(rad), math.sin(rad)
        nx, ny = -uy, ux
        diag = math.hypot(w, h)
        shift = ((t - self._span.start) * self._scroll * diag) % (diag * 0.4)
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(overlay)
        stroke_w = max(1.5, 0.004 * min(w, h))
        for i in range(max(1, self._count)):
            offset = -0.55 * diag + 1.1 * diag * (i + 0.5) / max(1, self._count)
            cx, cy = 0.5 * w + nx * offset + ux * (shift - 0.2 * diag), 0.5 * h + ny * offset + uy * (shift - 0.2 * diag)
            seg_len = diag * (0.28 + 0.18 * ((i * 3) % 4) / 3.0)
            p0 = (cx - ux * seg_len * 0.5, cy - uy * seg_len * 0.5)
            p1 = (cx + ux * seg_len * 0.5, cy + uy * seg_len * 0.5)
            if self._taper:
                _draw_tapered_stroke(d, p0, p1, stroke_w, max(0.5, stroke_w * 0.15), (*self._colour, alpha))
            else:
                d.line([p0, p1], fill=(*self._colour, alpha), width=max(1, round(stroke_w)))
        canvas.composite(overlay)
