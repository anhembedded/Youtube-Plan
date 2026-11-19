"""FX-25: timed muzzle/horizon flash bursts for night artillery scenes (PRO-006, EPIC-018D)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

from PIL import Image

from vidkit.core import Canvas, Colour, Ctx, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import fade

__all__ = ["ArtilleryFlash"]


class ArtilleryFlash(Overlay):
    """Creates radial light flashes at specified `bursts` timestamps with smooth quadratic decay.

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
    ) -> None:
        if not bursts:
            raise VidkitError("FX-25 needs at least one burst timestamp", fix='give `bursts` as a non-empty list of seconds or {"say": "..."} cues')
        if not 0.0 < peak <= 1.0:
            raise VidkitError(f"FX-25 `peak` must be in (0, 1], got {peak}", fix="use peak between 0.05 and 1.0")
        if decay <= 0:
            raise VidkitError(f"FX-25 `decay` must be > 0, got {decay}", fix="use positive decay seconds such as 0.45")
        if len(center) != 2 or not (0.0 <= center[0] <= 1.0 and 0.0 <= center[1] <= 1.0):
            raise VidkitError(f"FX-25 `center` must be (x, y) in 0..1, got {center}", fix="use center like [0.5, 0.45]")
        self._bursts = tuple(float(b) for b in bursts)
        self._span = Span.from_value(span)
        self._peak = float(peak)
        self._decay = float(decay)
        self._center = (float(center[0]), float(center[1]))
        self._colour = colour
        self._edge = edge
        self._cache: OrderedDict = OrderedDict()

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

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

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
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
