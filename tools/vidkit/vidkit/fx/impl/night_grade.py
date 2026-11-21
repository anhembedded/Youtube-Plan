"""FX-26: a night grade (darker, less colour, a cool tint) over the picture drawn below it (VK-81)."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageEnhance

from vidkit.core import Canvas, Colour, Ctx, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import fade

__all__ = ["NightGrade"]


class NightGrade(Overlay):
    """Regrades what the layers listed before it have drawn: it takes away `desaturate` of the colour, multiplies by a cool `tint` colour (`tint_strength`) and lowers the
    brightness by `darken`, all fading in and out over `edge` seconds. Layers listed after it (cards, dateline, source line) are not graded. It changes the look of a
    real picture only; it adds nothing to it (a night picture is still labelled with what it is).

    >>> NightGrade((0.0, 3.0)).fx_id
    'FX-26'
    """
    fx_id, title = "FX-26", "Night grade"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, span: Span | tuple[float, float], darken: float = 0.55, desaturate: float = 0.75, tint: Colour = (120, 160, 255),
                 tint_strength: float = 0.35, edge: float = 0.5) -> None:
        for name, value in (("darken", darken), ("desaturate", desaturate), ("tint_strength", tint_strength)):
            if not 0.0 <= value <= 1.0:
                raise VidkitError(f"FX-26 `{name}` must be between 0 and 1, got {value}", fix=f"write {name} between 0.0 and 1.0")
        if len(tint) != 3 or any(not 0 <= v <= 255 for v in tint):
            raise VidkitError(f"FX-26 `tint` must be three values 0 to 255, got {tuple(tint)}", fix="write tint like [120, 160, 255]")
        self._span, self._darken, self._desat = Span.from_value(span), float(darken), float(desaturate)
        self._tint, self._strength, self._edge = tuple(int(v) for v in tint), float(tint_strength), edge

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        rgb = canvas.image.convert("RGB")
        grey = rgb.convert("L").convert("RGB")
        out = Image.blend(rgb, grey, self._desat * a)
        mix = tuple(round(255 + (c - 255) * self._strength * a) for c in self._tint)
        out = ImageChops.multiply(out, Image.new("RGB", out.size, mix))
        out = ImageEnhance.Brightness(out).enhance(1.0 - self._darken * a)
        canvas.paste(out.convert("RGBA"), (0, 0))
