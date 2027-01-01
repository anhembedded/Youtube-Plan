"""FX-29: Cinema Letterbox 2.39:1 editorial title screen over archival imagery or literary black card (PRO-026)."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Canvas, Colour, Ctx, ImagePatch, Span, TextStyle, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import ease, fade
from .literary_style import draw_hairline, place_patch, render_tracked_text

__all__ = ["EditorialTitle"]

_STYLES = ("default", "literary")
_MODES = ("title", "quote")


class EditorialTitle(Overlay):
    """FX-29: 2.39:1 cinema letterbox editorial title, or in `style="literary"` (PRO-026) a clean borderless title/quote card
    with wide-tracked serif display typography, thin antique gold hairline, and matching serif subtitle (or italic quote).

    >>> EditorialTitle("The Strategic Hamlet Program", (0.0, 6.0)).known
    True
    """

    fx_id, title = "FX-29", "Editorial title"
    kind = LayerKind.OVERLAY
    glyph_only = True
    known = True

    def __init__(self, title: str, span: tuple[float, float], eyebrow: str = "", subtitle: str = "",
                 x: float = 0.5, y: float = 0.5, size: int = 74, edge: float | None = None,
                 style: str = "default", mode: str = "title", tracking: float | None = None,
                 sub_tracking: float = 0.08, accent: Colour | None = None, text_colour: Colour | None = None,
                 rule_opacity: float = 0.55, letterbox_rules: bool | None = None, scrim: bool | None = None,
                 background: Colour | None = None, drift_px: float = 0.0) -> None:
        if style not in _STYLES:
            raise VidkitError(f"the FX-29 `style` is {style!r}", fix=f"use one of: {', '.join(_STYLES)}")
        if mode not in _MODES:
            raise VidkitError(f"the FX-29 `mode` is {mode!r}", fix=f"use one of: {', '.join(_MODES)}")
        if not 0.0 <= rule_opacity <= 1.0:
            raise VidkitError(f"the FX-29 `rule_opacity` is {rule_opacity}", fix="use a value between 0 and 1")
        self._heading = title
        self._eyebrow = eyebrow
        self._subtitle = subtitle
        self._span = Span(span[0], span[1])
        self._x = x
        self._y = y
        self._size = size
        self._style = style
        self._mode = mode
        self._edge = (0.9 if style == "literary" else 0.35) if edge is None else float(edge)
        default_track = 0.22 if (style == "literary" and mode == "title") else 0.0
        self._tracking = default_track if tracking is None else float(tracking)
        self._sub_tracking = float(sub_tracking)
        self._accent = tuple(accent) if accent is not None else None
        self._text_colour = tuple(text_colour) if text_colour is not None else None
        self._rule_opacity = float(rule_opacity)
        self._letterbox_rules = (style == "default") if letterbox_rules is None else bool(letterbox_rules)
        self._scrim = (style == "default") if scrim is None else bool(scrim)
        self._background = tuple(background) if background is not None else None
        self._drift_px = float(drift_px)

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
        if self._style == "literary":
            self._draw_literary(canvas, t, ctx, a)
            return
        self._draw_default(canvas, t, ctx, a)

    def _draw_literary(self, canvas: Canvas, t: float, ctx: Ctx, a: float) -> None:
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        if self._background is not None:
            canvas.composite(ImagePatch(Image.new("RGBA", (w, h), (*self._background, round(255 * a))), (0, 0)))
        if self._letterbox_rules:
            self._draw_letterbox(canvas, ctx, a, k, show_rules=True)
        if self._scrim:
            self._draw_center_scrim(canvas, ctx, a)
        accent = self._accent if self._accent is not None else ctx.theme.accent
        colour = self._text_colour if self._text_colour is not None else ctx.theme.text
        cx = round(w * self._x)
        progress = ease(min(1.0, max(0.0, (t - self._span.start) / max(0.01, self._edge))))
        cy = round(h * self._y + (1.0 - progress) * self._drift_px * k)
        if self._mode == "quote":
            f_q = ctx.fonts.load_role("serif_italic", max(18, round(self._size * k)))
            patch = render_tracked_text(self._heading, f_q, self._tracking, colour, alpha=1.0)
            place_patch(canvas, patch, (cx, cy), "mm", a)
            return
        f_title = ctx.fonts.load_role("serif_semibold", max(22, round(self._size * k)))
        t_patch = render_tracked_text(self._heading, f_title, self._tracking, colour, alpha=1.0)
        place_patch(canvas, t_patch, (cx, cy - round(f_title.size * 0.24)), "mm", a)
        if self._subtitle:
            rule_y = cy + round(f_title.size * 0.40)
            rule_w = max(80, min(round(w * 0.30), t_patch.width - round(48 * k)))
            draw_hairline(canvas, cx - rule_w / 2, rule_y, rule_w, max(1.0, 0.9 * k), accent, self._rule_opacity * a)
            sub_col = tuple(round(c * 0.88) for c in colour)
            f_sub = ctx.fonts.load_role("serif", max(12, round(max(16.0, self._size * 0.31) * k)))
            s_patch = render_tracked_text(self._subtitle, f_sub, self._sub_tracking, sub_col, alpha=1.0)
            place_patch(canvas, s_patch, (cx, rule_y + round(30 * k)), "mm", a)

    def _draw_default(self, canvas: Canvas, t: float, ctx: Ctx, a: float) -> None:
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        self._draw_letterbox(canvas, ctx, a, k, show_rules=self._letterbox_rules)
        if self._scrim:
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
    def _draw_letterbox(canvas: Canvas, ctx: Ctx, a: float, k: float, show_rules: bool = True) -> None:
        w, h = canvas.size
        bar_h = max(12, round(h * 0.091))
        bar_col = (10, 12, 16, round(242 * a))
        bar = Image.new("RGBA", (w, bar_h), bar_col)
        canvas.composite(ImagePatch(bar, (0, 0)))
        canvas.composite(ImagePatch(bar, (0, h - bar_h)))
        if not show_rules:
            return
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
