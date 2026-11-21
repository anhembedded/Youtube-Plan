"""FX-19: Source tag layer with category color (VK-70, PRO-004)."""
from __future__ import annotations

from collections import OrderedDict
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Colour, Ctx, ImagePatch, Rect, Span, Theme, VidkitError
from vidkit.scene import LayerKind

from ..contracts.card_style import CardStyle
from ..contracts.overlay import Overlay
from .card_styles import PanelCardStyle
from .drawing import draw_spaced, fade, measure_spaced
from .ink_cache import cached_layer

__all__ = ["SourceTag", "SOURCE_CATEGORIES"]

SOURCE_CATEGORIES = ("testimony", "record", "photo", "today")


class SourceTag(Overlay):
    """FX-19: A small source tag card with category-colored badge and archive details.

    >>> SourceTag("record", "NARA Record Group 472", (0.0, 2.0)).fx_id
    'FX-19'
    """
    fx_id, title = "FX-19", "Source tag"
    kind, source = LayerKind.TEXT, ""
    DEFAULT_BADGES = {
        "testimony": "LỜI KỂ",
        "record": "HỒ SƠ",
        "photo": "ẢNH",
        "today": "NGÀY NAY",
    }

    def __init__(self, category: str, text: str, span: Span | tuple[float, float], country: str = "",
                 badge: str | None = None, y: float = 0.08, x: float | None = None,
                 edge: float = 0.3, size: int = 36, style: CardStyle | None = None) -> None:
        cat_lower = category.strip().lower()
        if cat_lower not in SOURCE_CATEGORIES:
            raise VidkitError(
                f"source category must be one of {', '.join(SOURCE_CATEGORIES)}, got {category!r}",
                fix=f"use one of: {', '.join(SOURCE_CATEGORIES)}"
            )
        self._category = cat_lower
        self._detail = text.strip()
        self._country = country.strip()
        self._badge = badge.strip() if badge is not None else self.DEFAULT_BADGES[cat_lower]
        self._span = Span.from_value(span)
        self._y = y
        self._x = x
        self._edge = edge
        self._size = size
        self._style = style if style is not None else PanelCardStyle()
        self._cache: OrderedDict = OrderedDict()

    @property
    def category(self) -> str:
        return self._category

    @property
    def detail(self) -> str:
        return self._detail

    @property
    def country(self) -> str:
        return self._country

    @property
    def badge(self) -> str:
        return self._badge

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        parts = [self._badge]
        if self._country:
            parts.append(self._country)
        if self._detail:
            parts.append(self._detail)
        return " · ".join(parts)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def _category_colour(self, theme: Theme) -> Colour:
        if self._category == "testimony":
            return theme.source_testimony
        if self._category == "record":
            return theme.source_record
        if self._category == "photo":
            return theme.source_photo
        if self._category == "today":
            return theme.source_today
        return theme.accent

    def _load_fonts(self, frame_size: tuple[int, int], ctx: Ctx):
        w, h = frame_size
        k = w / ctx.theme.reference_width
        min_f = 28 if w > h else 40
        detail_fs = max(min_f, round(self._size * k))
        badge_fs = max(round(min_f * 0.82), round(self._size * 0.85 * k))
        country_fs = max(round(min_f * 0.85), round(self._size * 0.90 * k))
        detail_role = self._style.detail_font_role()
        return (ctx.fonts.load_role("sans_bold", badge_fs), ctx.fonts.load_role("sans_bold", country_fs),
                ctx.fonts.load_role(detail_role, detail_fs), k, detail_fs, badge_fs)

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx):
        w, h = frame_size
        badge_font, country_font, detail_font, k, detail_fs, badge_fs = self._load_fonts(frame_size, ctx)
        badge_w = measure_spaced(self._badge, badge_font, ctx.theme.caps_tracking)
        pad_bx, pad_by = max(8, round(12 * k)), max(4, round(6 * k))
        pill_w, pill_h = badge_w + pad_bx * 2, round(badge_fs * 1.35) + pad_by * 2
        country_w = measure_spaced(self._country.upper(), country_font, ctx.theme.caps_tracking) if self._country else 0.0
        header_w = pill_w + (max(12, round(16 * k)) + country_w if self._country else 0.0)

        max_wrap = w * 0.72 if w > h else w * 0.82
        detail_lines = list(ctx.text.wrap(self._detail, detail_font, max_wrap, balance=False)) if self._detail else []
        detail_w = max((detail_font.getlength(line) for line in detail_lines), default=0.0)

        pad_h, pad_v = max(16, round(24 * k)), max(12, round(18 * k))
        card_w = max(header_w, detail_w) + pad_h * 2
        line_h, gap_v = round(detail_fs * 1.30), max(8, round(10 * k)) if detail_lines else 0
        card_h = pad_v * 2 + pill_h + gap_v + len(detail_lines) * line_h
        x0 = round(self._x * w) if self._x is not None else round(ctx.theme.safe_left * k)
        y0 = round(self._y * h)
        box = (x0, y0, x0 + card_w, y0 + card_h)

        return box, (badge_font, country_font, detail_font), (pill_w, pill_h, pad_bx, pad_by, pad_h, pad_v, gap_v, line_h), detail_lines

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        return Rect(*self._layout(size, ctx)[0])

    @property
    def static_spans(self) -> tuple[Span, ...]:
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def clear_cache(self) -> None:
        self._cache.clear()

    def _paint_patch(self, frame_size: tuple[int, int], ctx: Ctx, amount: float) -> ImagePatch:
        box, fonts, dims, lines = self._layout(frame_size, ctx)
        x0, y0, x1, y1 = box
        badge_font, country_font, detail_font = fonts
        pill_w, pill_h, pbx, pby, pad_h, pad_v, gap_v, line_h = dims
        k = frame_size[0] / ctx.theme.reference_width
        rule_w = max(1, round(ctx.theme.rule_weight * k))
        pad = rule_w + 4
        px0, py0 = max(0, math.floor(x0) - pad), max(0, math.floor(y0) - pad)
        px1, py1 = min(frame_size[0], math.ceil(x1) + pad), min(frame_size[1], math.ceil(y1) + pad)
        if px1 <= px0 or py1 <= py0:
            return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, frame_size)
        card_layer = Image.new("RGBA", (px1 - px0, py1 - py0), (0, 0, 0, 0))
        d = ImageDraw.Draw(card_layer)
        fill_col = self._style.fill(ctx.theme)
        out_col = self._style.outline(ctx.theme)
        sbox = (x0 - px0, y0 - py0, x1 - px0, y1 - py0)
        if ctx.theme.panel_opacity > 0.0:
            d.rounded_rectangle(sbox, radius=round(ctx.theme.corner_radius * k), fill=fill_col + (round(255 * amount * ctx.theme.panel_opacity),),
                                outline=out_col + (round(220 * amount),), width=rule_w)

        pill_box = (x0 + pad_h - px0, y0 + pad_v - py0, x0 + pad_h + pill_w - px0, y0 + pad_v + pill_h - py0)
        d.rounded_rectangle(pill_box, radius=max(2, round(4 * k)), fill=self._category_colour(ctx.theme) + (round(255 * amount),))
        draw_spaced(d, (x0 + pad_h + pbx - px0, y0 + pad_v + pby - py0), self._badge, badge_font, (255, 255, 255, round(255 * amount)), ctx.theme.caps_tracking)

        if self._country:
            cx, cy = x0 + pad_h + pill_w + max(12, round(16 * k)) - px0, y0 + pad_v + round((pill_h - country_font.size) / 2) - py0
            country_col = self._style.accent(ctx.theme)
            draw_spaced(d, (cx, cy), self._country.upper(), country_font, country_col + (round(255 * amount),), ctx.theme.caps_tracking)

        cur_y = y0 + pad_v + pill_h + gap_v - py0
        text_col = self._style.ink(ctx.theme) if ctx.theme.panel_opacity > 0.0 else ctx.theme.text
        stroke_kwargs = {} if ctx.theme.panel_opacity > 0.0 else {"stroke_width": max(1, round(2 * k)), "stroke_fill": ctx.theme.stroke + (round(255 * amount),)}
        for line in lines:
            d.text((x0 + pad_h - px0, cur_y), line, font=detail_font, fill=text_col + (round(255 * amount),), anchor="lt", **stroke_kwargs)
            cur_y += line_h
        return ImagePatch(card_layer, (px0, py0), False, None, frame_size)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        amount = self.amount(t)
        if amount <= 0:
            return
        if amount >= 1.0:
            patch = cached_layer(self._cache, canvas.size, (ctx.theme, ctx.fonts, ctx.text),
                                 lambda: self._paint_patch(canvas.size, ctx, 1.0), limit=2)
            canvas.composite(patch)
            return
        canvas.composite(self._paint_patch(canvas.size, ctx, amount))
