"""FX-29: Cinema Letterbox 2.39:1 editorial title screen over archival imagery."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Canvas, Ctx, ImagePatch, Span, TextStyle
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import ease, fade

__all__ = ["EditorialTitle"]


class EditorialTitle(Overlay):
    """FX-29: 2.39:1 cinema letterbox opening title with bronze hairlines, radial center scrim, centered eyebrow, serif title, and subtitle.

    >>> EditorialTitle("The Strategic Hamlet Program", (0.0, 6.0)).known
    True
    """

    fx_id, title = "FX-29", "Editorial title"
    kind = LayerKind.OVERLAY
    glyph_only = True
    known = True

    def __init__(self, title: str, span: tuple[float, float], eyebrow: str = "", subtitle: str = "",
                 x: float = 0.5, y: float = 0.5, size: int = 74, edge: float = 0.35) -> None:
        self._heading = title
        self._eyebrow = eyebrow
        self._subtitle = subtitle
        self._span = Span(span[0], span[1])
        self._x = x
        self._y = y
        self._size = size
        self._edge = edge

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return " ".join(p for p in (self._eyebrow, self._heading, self._subtitle) if p)

    @property
    def source(self) -> str | None:
        return None

    def amount(self, t: float) -> float:
        return fade(t, self._span.start, self._span.end, self._edge)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        self._draw_letterbox(canvas, ctx, a, k)
        self._draw_center_scrim(canvas, ctx, a)
        progress = ease(min(1.0, max(0.0, (t - self._span.start) / 0.55)))
        cx = round(w * 0.5)
        cy = round(h * 0.5 + (1.0 - progress) * 14 * k)
        stroke = max(1, round(2 * k))
        f_title = ctx.fonts.load_role("serif_semibold", max(18, round(self._size * k)))
        if self._eyebrow:
            f_eye = ctx.fonts.load(max(10, round(20 * k)), bold=True)
            eye_y = cy - round(f_title.size * 0.88) - round(26 * k)
            st_e = TextStyle(ctx.theme.accent, round(255 * a), ctx.theme.stroke, stroke)
            canvas.composite(ctx.text.render_lines(canvas.size, [self._eyebrow], f_eye, (cx, eye_y), st_e, 1.1))
            top_rw = max(4, round(250 * k * progress))
            top_rule = Image.new("RGBA", (top_rw, max(1, round(1.5 * k))), (*ctx.theme.accent, round(210 * a)))
            canvas.composite(ImagePatch(top_rule, (cx - top_rw // 2, eye_y + round(18 * k))))
        st_t = TextStyle(ctx.theme.text, round(255 * a), ctx.theme.stroke, max(2, round(3 * k)))
        canvas.composite(ctx.text.render_lines(canvas.size, [self._heading], f_title, (cx, cy), st_t, 1.15))
        if self._subtitle:
            bot_rw = max(4, round(130 * k * progress))
            bot_rule_y = cy + round(f_title.size * 0.62)
            bot_rule = Image.new("RGBA", (bot_rw, max(1, round(1.5 * k))), (*ctx.theme.accent, round(210 * a)))
            canvas.composite(ImagePatch(bot_rule, (cx - bot_rw // 2, bot_rule_y)))
            f_sub = ctx.fonts.load(max(12, round(23 * k)), bold=False)
            st_s = TextStyle((214, 218, 224), round(255 * a), ctx.theme.stroke, stroke)
            canvas.composite(ctx.text.render_lines(canvas.size, [self._subtitle], f_sub, (cx, bot_rule_y + round(26 * k)), st_s, 1.15))

    @staticmethod
    def _draw_letterbox(canvas: Canvas, ctx: Ctx, a: float, k: float) -> None:
        w, h = canvas.size
        bar_h = max(12, round(h * 0.091))
        bar_col = (10, 12, 16, round(242 * a))
        bar = Image.new("RGBA", (w, bar_h), bar_col)
        canvas.composite(ImagePatch(bar, (0, 0)))
        canvas.composite(ImagePatch(bar, (0, h - bar_h)))
        line_h = max(1, round(1.5 * k))
        line = Image.new("RGBA", (w, line_h), (*ctx.theme.accent, round(160 * a)))
        canvas.composite(ImagePatch(line, (0, bar_h)))
        canvas.composite(ImagePatch(line, (0, h - bar_h - line_h)))

    @staticmethod
    def _draw_center_scrim(canvas: Canvas, ctx: Ctx, a: float) -> None:
        w, h = canvas.size
        y0, y1 = round(h * 0.24), round(h * 0.76)
        sh = y1 - y0
        if sh <= 0:
            return
        alpha = EditorialTitle._scrim_alpha(w, sh, a)
        patch = Image.new("RGBA", (w, sh), (10, 12, 16, 0))
        patch.putalpha(alpha)
        canvas.composite(ImagePatch(patch, (0, y0)))

    @staticmethod
    def _scrim_alpha(w: int, sh: int, a: float) -> Image.Image:
        """Compute radial center scrim alpha mask using numpy when available, else Pillow (D-116).

        >>> EditorialTitle._scrim_alpha(40, 20, 1.0).size
        (40, 20)
        """
        try:
            import numpy as np
        except ImportError:
            return EditorialTitle._scrim_alpha_pillow(w, sh, a)
        yy, xx = np.ogrid[:sh, :w]
        dist = np.sqrt(((xx - w * 0.5) / max(1.0, w * 0.44)) ** 2 + ((yy - sh * 0.5) / max(1.0, sh * 0.50)) ** 2)
        alpha = (np.clip(1.0 - dist, 0.0, 1.0) ** 1.35 * 145 * a).astype(np.uint8)
        return Image.fromarray(alpha, "L")

    @staticmethod
    def _scrim_alpha_pillow(w: int, sh: int, a: float) -> Image.Image:
        """Pure-Pillow fallback for the radial center scrim alpha mask (D-116).

        >>> EditorialTitle._scrim_alpha_pillow(40, 20, 1.0).size
        (40, 20)
        """
        g = Image.radial_gradient("L")
        edge = max(1, g.getpixel((128, 0)))
        rx, ry = max(1.0, w * 0.44), max(1.0, sh * 0.5)
        g = g.resize((max(1, round(2 * rx)), max(1, round(2 * ry))), Image.BILINEAR)
        field = Image.new("L", (w, sh), 255)
        field.paste(g, (round(w / 2 - rx), round(sh / 2 - ry)))
        lut = [round(max(0.0, min(1.0, 1.0 - v / edge)) ** 1.35 * 145 * a) for v in range(256)]
        return field.point(lut)
