"""Head-unit (`U`) anchored Manpu emotion symbol layer for `vidkit.comic` (VK-159)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Picture, Rect, Span
from vidkit.scene import LayerKind

from ..contracts import ComicFxEffect
from ..models import ComicMotionTag, ManpuAnchorSpec

__all__ = ["ManpuOverlayLayer"]


def _draw_manpu_fallback(kind: str, size: int) -> Image.Image:
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    w = max(1, size // 12)
    if kind == "sweat":
        d.polygon([(size * 0.5, size * 0.1), (size * 0.82, size * 0.65), (size * 0.5, size * 0.9), (size * 0.18, size * 0.65)],
                  fill=(138, 214, 255, 245), outline=(20, 24, 34, 255), width=w)
    elif kind == "shock_burst":
        cx = cy = size * 0.5
        pts = [(cx + size * (0.45 if i % 2 == 0 else 0.2) * math.cos(math.pi * i / 6),
                cy + size * (0.45 if i % 2 == 0 else 0.2) * math.sin(math.pi * i / 6)) for i in range(12)]
        d.polygon(pts, fill=(255, 232, 85, 245), outline=(20, 24, 34, 255), width=w)
    elif kind == "anger_vein":
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            d.line([(size * 0.5 + sx * size * 0.1, size * 0.5 + sy * size * 0.35),
                    (size * 0.5 + sx * size * 0.1, size * 0.5 + sy * size * 0.1),
                    (size * 0.5 + sx * size * 0.35, size * 0.5 + sy * size * 0.1)], fill=(230, 50, 60, 245), width=w)
    elif kind == "sparkle":
        c = size * 0.5
        d.polygon([(c, size * 0.08), (c + size * 0.12, c - size * 0.12), (size * 0.92, c), (c + size * 0.12, c + size * 0.12),
                   (c, size * 0.92), (c - size * 0.12, c + size * 0.12), (size * 0.08, c), (c - size * 0.12, c - size * 0.12)],
                  fill=(255, 240, 120, 245), outline=(20, 24, 34, 255), width=w)
    elif kind == "gloom_lines":
        for x in (0.25, 0.5, 0.75):
            d.line([(size * x, size * 0.15), (size * x, size * 0.85)], fill=(70, 85, 120, 220), width=w)
    else:
        d.arc([size * 0.28, size * 0.15, size * 0.72, size * 0.55], 180, 45, fill=(255, 225, 90, 245), width=w)
        d.ellipse([size * 0.44, size * 0.74, size * 0.56, size * 0.86], fill=(255, 225, 90, 245))
    return im


class ManpuOverlayLayer(ComicFxEffect):
    """Places a pre-loaded `Picture` or procedural Manpu icon relative to `head_center_ratio` in `U` units.

    >>> from vidkit.core import Span
    >>> ManpuOverlayLayer(ManpuAnchorSpec("sweat"), Span(0.0, 1.0)).comic_tag().role
    'comic_fx'
    """

    def __init__(self, spec: ManpuAnchorSpec, span: Span, picture: Picture | None = None) -> None:
        self._spec = spec
        self._span = span
        self._picture = picture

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

    @property
    def moving(self) -> bool:
        return self._spec.pulse_hz > 0

    def comic_tag(self) -> ComicMotionTag:
        return ComicMotionTag(role="comic_fx", disruptive=False)

    def _center_and_px(self, t: float, size: tuple[int, int]) -> tuple[float, float, int]:
        w, h = size
        aspect = w / max(1, h)
        hu = self._spec.head_height_u_ratio
        cx = (self._spec.head_center_ratio[0] + self._spec.offset_u[0] * hu / aspect) * w
        cy = (self._spec.head_center_ratio[1] + self._spec.offset_u[1] * hu) * h
        pulse = 1.0 + 0.08 * math.sin(2.0 * math.pi * self._spec.pulse_hz * max(0.0, t - self._span.start)) if self._spec.pulse_hz > 0 else 1.0
        px = max(4, round(self._spec.size_u * hu * h * pulse))
        return cx, cy, px

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if not self.active(t):
            return None
        cx, cy, px = self._center_and_px(t, size)
        r = px * 0.5
        return Rect(max(0.0, cx - r), max(0.0, cy - r), min(float(size[0]), cx + r), min(float(size[1]), cy + r))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        w, h = canvas.size
        cx, cy, px = self._center_and_px(t, (w, h))
        icon = self._picture.image.convert("RGBA").resize((px, px), Image.Resampling.LANCZOS) if self._picture else _draw_manpu_fallback(self._spec.kind, px)
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(icon, (round(cx - px / 2), round(cy - px / 2)))
        canvas.composite(frame)
