"""FX-25: timed muzzle/horizon flash bursts for night artillery scenes (PRO-006, EPIC-018D)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Colour, Ctx, Span, TextStyle, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import fade

__all__ = ["ArtilleryFlash"]

HORIZON_LABELS = ("Illustration of gunfire flashes, not footage", "Minh họa chớp pháo, không phải tư liệu")

class ArtilleryFlash(Overlay):
    """Creates radial light flashes at specified `bursts` timestamps with smooth quadratic decay. With `horizon` (a fraction of the frame height) the flashes are small, low
    glows at `spots` (fractions of the width) along that line instead of a glow over the whole frame; each burst lights `salvo` neighbouring spots. A horizon flash is an
    illustration, never footage, so it always carries `label` on screen for the whole span (VK-81).

    >>> ArtilleryFlash([0.5, 1.5], (0.0, 3.0)).fx_id
    'FX-25'
    """
    fx_id, title = "FX-25", "Artillery flash"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(
        self,
        bursts: Sequence[float],
        span: Span | tuple[float, float],
        peak: float = 0.55,
        decay: float = 0.45,
        center: tuple[float, float] = (0.5, 0.45),
        colour: Colour | None = None,
        edge: float = 0.1,
        horizon: float | None = None,
        spots: Sequence[float] = (0.18, 0.34, 0.5, 0.66, 0.82),
        salvo: int = 2,
        size: float = 0.07,
        label: str = HORIZON_LABELS[0],
    ) -> None:
        if not bursts:
            raise VidkitError("FX-25 needs at least one burst timestamp", fix='give `bursts` as a non-empty list of seconds or {"say": "..."} cues')
        if not 0.0 < peak <= 1.0:
            raise VidkitError(f"FX-25 `peak` must be in (0, 1], got {peak}", fix="use peak between 0.05 and 1.0")
        if decay <= 0:
            raise VidkitError(f"FX-25 `decay` must be > 0, got {decay}", fix="use positive decay seconds such as 0.45")
        if len(center) != 2 or not (0.0 <= center[0] <= 1.0 and 0.0 <= center[1] <= 1.0):
            raise VidkitError(f"FX-25 `center` must be (x, y) in 0..1, got {center}", fix="use center like [0.5, 0.45]")
        if horizon is not None and not 0.0 < horizon < 1.0:
            raise VidkitError(f"FX-25 `horizon` must be in (0, 1), got {horizon}", fix="use horizon like 0.6 (a fraction of the frame height)")
        self._check_horizon(horizon, label, spots, salvo, size)
        self._horizon, self._spots, self._salvo, self._size, self.label = horizon, tuple(float(x) for x in spots), int(salvo), float(size), label.strip() if isinstance(label, str) else ""
        self._bursts = tuple(float(b) for b in bursts)
        self._span = Span.from_value(span)
        self._peak = float(peak)
        self._decay = float(decay)
        self._center = (float(center[0]), float(center[1]))
        self._colour = colour
        self._edge = edge
        self._cache: OrderedDict = OrderedDict()

    @staticmethod
    def _check_horizon(horizon, label, spots, salvo, size) -> None:
        if horizon is None:
            return
        if not isinstance(label, str) or label.strip() not in HORIZON_LABELS:
            raise VidkitError("FX-25 horizon flashes need an illustration disclaimer",
                              fix=f"use either {HORIZON_LABELS[0]!r} or {HORIZON_LABELS[1]!r} as label, or omit label for English")
        if not spots or any(not 0 <= x <= 1 for x in spots) or not 1 <= salvo or not 0 < size < 1:
            raise VidkitError("FX-25 has invalid horizon flash positions, salvo or size",
                              fix="give spots and size as frame fractions, and a positive salvo count")

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    @property
    def has_disclaimer(self) -> bool:
        """Whether this effect draws the mandatory horizon-flash disclaimer."""
        return self._horizon is not None

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def intensity(self, t: float) -> float:
        """Flash strength 0..peak at scene second `t`."""
        a = self.amount(t)
        if a <= 0:
            return 0.0
        strength = 0.0
        for b in self._bursts:
            dt = t - b
            if 0.0 <= dt < self._decay:
                u = dt / self._decay
                strength = max(strength, self._peak * ((1.0 - u) ** 2))
        return strength * a

    def _mask(self, size: tuple[int, int]) -> Image.Image:
        key = (size, self._center)
        hit = self._cache.get(key)
        if hit is not None:
            self._cache.move_to_end(key)
            return hit
        w, h = size
        rad = Image.radial_gradient("L")
        side = max(w, h) * 2
        scaled = rad.resize((side, side), Image.Resampling.BILINEAR)
        cx, cy = round(w * self._center[0]), round(h * self._center[1])
        x0, y0 = side // 2 - cx, side // 2 - cy
        cropped = scaled.crop((x0, y0, x0 + w, y0 + h)).point(lambda v: 255 - v)
        self._cache[key] = cropped
        while len(self._cache) > 2:
            self._cache.popitem(last=False)
        return cropped

    def _draw_horizon(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        """The flashes at the spots of the bursts that are alive at `t`, and the label of the illustration."""
        w, h = canvas.size
        k, col = w / ctx.theme.reference_width, self._colour or ctx.theme.accent
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        glow, a, y = ImageDraw.Draw(layer), self.amount(t), h * self._horizon
        for i, b in enumerate(self._bursts):
            u = (t - b) / self._decay
            if not 0.0 <= u < 1.0:
                continue
            strength = self._peak * (1.0 - u) ** 2 * a
            for j in range(self._salvo):
                x = w * self._spots[(i * self._salvo + j) % len(self._spots)]
                for scale, share in ((1.0, 0.35), (0.55, 0.6), (0.22, 1.0)):
                    r = w * self._size * scale * (0.7 + 0.3 * (1.0 - u))
                    glow.ellipse((x - r, y - r * 0.45, x + r, y + r * 0.45), fill=col + (round(255 * strength * share),))
                glow.ellipse((x - w * self._size * 0.09, y - w * self._size * 1.1, x + w * self._size * 0.09, y + w * self._size * 0.1), fill=col + (round(255 * strength * 0.8),))
        canvas.composite(layer)
        font = ctx.fonts.load(max(8, round(28 * k)), bold=False)
        canvas.composite(ctx.text.render_lines(canvas.size, [self.label], font, (w / 2, min(y + 70 * k, h - 30 * k)), TextStyle(ctx.theme.text, round(200 * a), ctx.theme.stroke, max(1, round(2 * k))), 1.25))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if self._horizon is not None:
            if self.amount(t) > 0:
                self._draw_horizon(canvas, t, ctx)
            return
        strength = self.intensity(t)
        if strength <= 0:
            return
        col = self._colour or ctx.theme.accent
        mask = self._mask(canvas.size)
        flash = Image.new("RGBA", canvas.size, col + (0,))
        flash.putalpha(mask.point(lambda v: round(v * strength)))
        canvas.composite(flash)

    def clear_cache(self) -> None:
        self._cache.clear()
