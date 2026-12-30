"""Deterministic 2.5D MasterFrame motion layer for `vidkit.comic` (VK-157)."""
from __future__ import annotations

import math
from typing import Literal

from PIL import Image

from vidkit.core import Canvas, Ctx, Picture, Rect, Span
from vidkit.scene import LayerKind

from ..contracts import MasterFrameMotion
from ..models import ComicError, ComicMotionTag

__all__ = ["MasterFrameMotionLayer"]


class MasterFrameMotionLayer(MasterFrameMotion):
    """Applies subtle deterministic 2.5D motion (`static`, `breath`, `bob`, `slide_in`, `parallax`) to a plate.

    >>> from PIL import Image
    >>> from vidkit.core import Picture, Span
    >>> MasterFrameMotionLayer(Picture(Image.new("RGBA", (8, 8)), (0, 0, 0)), Span(0.0, 1.0)).comic_tag().role
    'comic_layer'
    """

    def __init__(
        self,
        picture: Picture,
        span: Span,
        motion_kind: Literal["static", "breath", "bob", "slide_in", "parallax"] = "static",
        amplitude_ratio: float = 0.015,
        period_seconds: float = 2.0,
        source: str = "MasterFrame",
        span_offset: float = 0.0,
        total_seconds: float | None = None,
    ) -> None:
        if motion_kind != "static" and period_seconds <= 0:
            raise ComicError("period_seconds must be > 0 for animated motion_kind", fix="set positive period_seconds")
        self._picture = picture
        self._span = span
        self._motion = motion_kind
        self._amp = amplitude_ratio
        self._period = period_seconds
        self._source = source
        self._span_offset = float(span_offset)
        self._total_seconds = float(total_seconds) if total_seconds else None

    @property
    def kind(self) -> LayerKind:
        return LayerKind.IMAGE if self._source else LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def text(self) -> str:
        return ""

    @property
    def moving(self) -> bool:
        return self._motion != "static"

    def comic_tag(self) -> ComicMotionTag:
        return ComicMotionTag(role="comic_layer", disruptive=False)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return Rect(0.0, 0.0, float(size[0]), float(size[1])) if self.active(t) else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        w, h = canvas.size
        dt = self._span_offset + max(0.0, t - self._span.start)
        src = self._picture.image.convert("RGBA")
        if self._motion == "breath":
            scale = 1.0 + self._amp * (0.5 - 0.5 * math.cos(2.0 * math.pi * dt / self._period))
            nw, nh = max(2, round(w * scale)), max(2, round(h * scale))
            resized = src.resize((nw, nh), Image.Resampling.LANCZOS)
            x0, y0 = (nw - w) // 2, (nh - h) // 2
            canvas.composite(resized.crop((x0, y0, x0 + w, y0 + h)))
            return
        dy = round(self._amp * h * math.sin(2.0 * math.pi * dt / self._period)) if self._motion == "bob" else 0
        dx = round(self._amp * w * math.sin(2.0 * math.pi * dt / self._period)) if self._motion == "parallax" else 0
        if self._motion == "slide_in":
            u = min(1.0, dt / self._period)
            dx = round(self._amp * w * (1.0 - u))
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        base = src if src.size == (w, h) else src.resize((w, h), Image.Resampling.LANCZOS)
        frame.paste(base, (dx, dy))
        canvas.composite(frame)
