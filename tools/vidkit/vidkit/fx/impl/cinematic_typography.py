"""Lower-third serif typography layer for cinematic scenes."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Canvas, Ctx, ImagePatch, Span, TextStyle
from vidkit.scene import Layer, LayerKind

from .drawing import fade

__all__ = ["CinematicTypography"]


class CinematicTypography(Layer):
    """Title/chapter/ending words as a lower-third, never a paper plate.

    ``span_offset``/``total_seconds`` let the timeline compiler split one
    overlay across several video beats while the fade still follows the
    overlay's own clock.

    >>> CinematicTypography((0.0, 4.0), "CHƯƠNG HAI", kicker="x").amount(2.0)
    1.0
    """

    kind = LayerKind.TEXT
    glyph_only = True

    def __init__(self, span: Span | tuple[float, float], title: str, kicker: str = "", subtitle: str = "",
                 span_offset: float = 0.0, total_seconds: float | None = None, align: str = "left") -> None:
        self._span = Span.from_value(span)
        self._title, self._kicker, self._subtitle = title, kicker, subtitle
        self._offset = float(span_offset)
        self._total = float(total_seconds) if total_seconds else max(0.01, self._span[1] - self._span[0])
        self._align = align if align in ("left", "center") else "left"

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return " ".join(p for p in (self._kicker, self._title, self._subtitle) if p)

    @property
    def moving(self) -> bool:
        return True

    def amount(self, t: float) -> float:
        local = self._offset + (t - self._span[0])
        return fade(local, 0.0, self._total, min(0.7, self._total / 3))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0 or not self._title:
            return
        w, h = canvas.size
        k = w * 0.0005208
        scrim_h = round(h * 0.30)
        scrim = Image.new("RGBA", (w, scrim_h), (5, 4, 3, 0))
        alpha = Image.linear_gradient("L").resize((w, scrim_h)).point(lambda v: round(v * 0.52 * a))
        scrim.putalpha(alpha)
        canvas.composite(ImagePatch(scrim, (0, h - scrim_h)))
        title_font = ctx.fonts.load_role("serif_semibold", max(20, round(58 * k)))
        small_font = ctx.fonts.load_role("sans_bold", max(11, round(22 * k)))
        sub_font = ctx.fonts.load_role("serif", max(13, round(30 * k)))
        title_w, _ = ctx.text.measure([self._title], title_font)
        x = w // 2 if self._align == "center" else round(112 * k) + title_w / 2
        base = h - round(118 * k)
        if self._kicker:
            canvas.composite(ctx.text.render_lines(canvas.size, [self._kicker], small_font,
                                                   (x, base - round(74 * k)),
                                                   TextStyle((232, 196, 150), round(235 * a), (0, 0, 0), max(1, round(2 * k))), 1.1))
            rule_w = round(92 * k)
            rule_x = round(x - title_w / 2) if self._align == "left" else round(x - rule_w / 2)
            rule = Image.new("RGBA", (rule_w, max(1, round(3 * k))), (196, 64, 48, round(235 * a)))
            canvas.composite(ImagePatch(rule, (rule_x, base - round(48 * k))))
        canvas.composite(ctx.text.render_lines(canvas.size, [self._title], title_font, (x, base),
                                               TextStyle((246, 238, 224), round(248 * a), (0, 0, 0), max(1, round(2 * k))), 1.1))
        if self._subtitle:
            canvas.composite(ctx.text.render_lines(canvas.size, [self._subtitle], sub_font,
                                                   (x, base + round(58 * k)),
                                                   TextStyle((226, 214, 196), round(235 * a), (0, 0, 0), max(1, round(2 * k))), 1.1))
