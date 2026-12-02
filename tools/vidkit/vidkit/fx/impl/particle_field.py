"""ParticleField: a seeded field of drifting particles over the picture (VK-133, D-199 section 3.6)."""
from __future__ import annotations

import math
import random

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Span, VidkitError
from vidkit.scene import Layer, LayerKind

from ..models.particle_preset import ParticlePreset

__all__ = ["ParticleField", "MAX_PARTICLES", "PREVIEW_PARTICLES", "PREVIEW_WIDTH"]

MAX_PARTICLES = 500      # D-199 section 3.6: the ceiling at full size
PREVIEW_PARTICLES = 100  # and in a preview render
PREVIEW_WIDTH = 900      # a frame narrower than this counts as a preview


class ParticleField(Layer):
    """Draws `count` particles of `preset` inside `region` (frame shares `(x0, y0, x1, y1)`); a particle's place depends only on `seed`, its index and `t`, so the same seed gives the same picture.

    >>> ParticleField(Span(0.0, 1.0), ParticlePreset("p", 3, 0, 0.1, 0, (255, 255, 255), 0.5, "dot", 0.0, 10), 10, 1).detail_at(0.0)
    'particles p count=10 seed=1'
    """

    def __init__(self, span: Span, preset: ParticlePreset, count: int, seed: int, region: tuple[float, float, float, float] = (0.0, 0.0, 1.0, 1.0)) -> None:
        if not 0 <= count <= MAX_PARTICLES:
            raise VidkitError(f"particle count {count} is outside 0..{MAX_PARTICLES}", fix=f"write `count` between 0 and {MAX_PARTICLES} (preview renders cap it at {PREVIEW_PARTICLES})")
        if not (0.0 <= region[0] < region[2] <= 1.0 and 0.0 <= region[1] < region[3] <= 1.0):
            raise VidkitError(f"particle region {region} is not inside the frame", fix="write `region: [x0, y0, x1, y1]` as shares of the frame with x0 < x1 and y0 < y1")
        self._span, self._preset, self._count, self._seed, self._region = span, preset, count, seed, region
        rng = random.Random(seed)
        self._base = tuple((rng.random(), rng.random(), rng.uniform(0.6, 1.4), rng.uniform(0.0, 6.2832)) for _ in range(count))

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
        return True

    def shown(self, width: int) -> int:
        """How many particles draw at a frame `width` (the preview cap applies below `PREVIEW_WIDTH`)."""
        return min(self._count, PREVIEW_PARTICLES) if width < PREVIEW_WIDTH else self._count

    def detail_at(self, t: float) -> str | None:
        """For `--info`: the preset, the count and the seed (VK-133)."""
        return f"particles {self._preset.name} count={self._count} seed={self._seed}"

    def positions(self, t: float, n: int) -> list[tuple[float, float, float]]:
        """The first `n` particles at `t` as `(x, y, alpha)` in frame shares, wrapped inside the region."""
        p, (x0, y0, x1, y1) = self._preset, self._region
        out = []
        for u, v, speed, phase in self._base[:n]:
            x = (u + p.vx * speed * t + p.sway * math.sin(t * 1.7 + phase)) % 1.0
            y = (v + p.vy * speed * t) % 1.0
            flick = 1.0 - p.flicker * (0.5 + 0.5 * math.sin(t * 6.0 + phase * 3.0))
            out.append((x0 + x * (x1 - x0), y0 + y * (y1 - y0), p.alpha * flick))
        return out

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        pts = self.positions(t, self.shown(w))
        if not pts:
            return
        k, p = w / ctx.theme.reference_width, self._preset
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(overlay)
        r = max(1.0, p.size * k / 2.0)
        for x, y, a in pts:
            cx, cy, col = x * w, y * h, p.colour + (round(255 * a),)
            if p.shape == "streak":
                d.line((cx, cy, cx - p.vx * h * 0.05, cy - p.vy * h * 0.05), fill=col, width=max(1, round(p.size * k)))
            else:
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
        canvas.composite(overlay)
