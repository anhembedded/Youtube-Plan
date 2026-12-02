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
                 edge: float = 0.3, size: int = 36, style: CardStyle | None = None, panel: bool = True) -> None:
        cat_lower = category.strip().lower()
        if cat_lower not in SOURCE_CATEGORIES:
            raise VidkitError(
                f"source category must be one of {', '.join(SOURCE_CATEGORIES)}, got {category!r}",
                fix=f"use one of: {', '.join(SOURCE_CATEGORIES)}"
            )
        if size <= 0:
            raise VidkitError(f"source tag size must be positive, got {size!r}", fix="set size >= 12")
        if edge < 0:
            raise VidkitError(f"source tag edge must be non-negative, got {edge!r}", fix="set edge >= 0.0")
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
        self._panel = bool(panel)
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
        return " · ".join(p for p in (self._badge, self._country, self._detail) if p)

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

    def _is_compact(self) -> bool:
        return self._size < 28

    def _spacing(self, k: float, has_detail: bool) -> tuple[int, int, int, int, int, int]:
        if self._is_compact():
            # Compact corner-tag proportions calibrated visually against 1080p documentary frames (EP03 review).
            return (max(1, round(7 * k)), max(1, round(3 * k)), max(2, round(12 * k)),
                    max(2, round(8 * k)), max(2, round(10 * k)), max(1, round(5 * k)) if has_detail else 0)
        return (max(2, round(12 * k)), max(1, round(6 * k)), max(4, round(24 * k)),
                max(4, round(18 * k)), max(4, round(16 * k)), max(2, round(10 * k)) if has_detail else 0)

    def _load_fonts(self, frame_size: tuple[int, int], ctx: Ctx) -> tuple:
        w, h = frame_size
        k = w / ctx.theme.reference_width
        compact = self._is_compact()
        # Compact tags honor explicit size down to a 12 px readability floor; standard tags preserve CR-2 floors.
        min_f = 12 if compact else (28 if w > h else 40)
        detail_fs = max(6, round(max(min_f, self._size) * k))
        badge_fs = max(5, round(max(min_f * 0.82, self._size * (0.72 if compact else 0.85)) * k))
        country_fs = max(5, round(max(min_f * 0.85, self._size * (0.78 if compact else 0.90)) * k))
        detail_role = self._style.detail_font_role()
        return (ctx.fonts.load_role("sans_bold", badge_fs), ctx.fonts.load_role("sans_bold", country_fs),
                ctx.fonts.load_role(detail_role, detail_fs), k, detail_fs, badge_fs)

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx) -> tuple:
        w, h = frame_size
        badge_font, country_font, detail_font, k, detail_fs, badge_fs = self._load_fonts(frame_size, ctx)
        max_wrap = w * 0.72 if w > h else w * 0.82
        detail_lines = list(ctx.text.wrap(self._detail, detail_font, max_wrap, balance=False)) if self._detail else []
        pad_bx, pad_by, pad_h, pad_v, gap_c, gap_v = self._spacing(k, bool(detail_lines))
        compact = self._is_compact()
        if not self._panel:
            pad_h, pad_v = 0, 0
        has_badge = bool(self._badge)
        has_header = has_badge or bool(self._country)
        badge_w = measure_spaced(self._badge, badge_font, ctx.theme.caps_tracking) if has_badge else 0.0
        pill_w = (badge_w + (pad_bx * 2 if self._panel else 0)) if has_badge else 0.0
        pill_h = (round(badge_fs * (1.22 if compact else 1.35)) + (pad_by * 2 if self._panel else 0)) if has_badge else (round(country_font.size * 1.2) if has_header else 0)
        if not has_header:
            gap_v = 0
        country_w = measure_spaced(self._country.upper(), country_font, ctx.theme.caps_tracking) if self._country else 0.0
        header_w = pill_w + (gap_c + country_w if self._country and has_badge else country_w)
        detail_w = max((detail_font.getlength(line) for line in detail_lines), default=0.0)
        card_w = max(header_w, detail_w) + pad_h * 2
        line_h = round(detail_fs * (1.22 if compact else 1.30))
        card_h = pad_v * 2 + pill_h + gap_v + len(detail_lines) * line_h
        x0 = round(self._x * w) if self._x is not None else round(ctx.theme.safe_left * k)
        y0 = round(self._y * h)
        box = (x0, y0, x0 + card_w, y0 + card_h)
        return box, (badge_font, country_font, detail_font), (pill_w, pill_h, pad_bx, pad_by, pad_h, pad_v, gap_v, line_h), detail_lines

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0 or size[0] <= 0 or size[1] <= 0 or ctx.theme.reference_width <= 0:
            return None
        return Rect(*self._layout(size, ctx)[0])

    @property
    def static_spans(self) -> tuple[Span, ...]:
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def clear_cache(self) -> None:
        self._cache.clear()

    def _draw_chrome(self, d: ImageDraw.ImageDraw, origin: tuple[int, int], box: tuple[float, float, float, float],
                     dims: tuple[float, ...], country_font, badge_font, k: float, rule_w: int,
                     amount: float, ctx: Ctx, gap_c: int) -> None:
        x0, y0, x1, y1 = box
        px0, py0 = origin
        pill_w, pill_h, pbx, pby, pad_h, pad_v, _, _ = dims
        compact = self._is_compact()
        if self._panel and ctx.theme.panel_opacity > 0.0:
            # Subtle documentary glass fill & outline (0.68 fill cap, 105 outline alpha) when compact.
            panel_op = min(ctx.theme.panel_opacity, 0.68) if compact else ctx.theme.panel_opacity
            card_r = round((min(ctx.theme.corner_radius, 5) if compact else ctx.theme.corner_radius) * k)
            out_a = round((105 if compact else 220) * amount)
            d.rounded_rectangle((x0 - px0, y0 - py0, x1 - px0, y1 - py0), radius=card_r,
                                fill=self._style.fill(ctx.theme) + (round(255 * amount * panel_op),),
                                outline=self._style.outline(ctx.theme) + (out_a,), width=rule_w)
        if self._badge:
            pill_box = (x0 + pad_h - px0, y0 + pad_v - py0, x0 + pad_h + pill_w - px0, y0 + pad_v + pill_h - py0)
            pill_r, pill_a = max(1, round((2.5 if compact else 4) * k)), round((230 if compact else 255) * amount)
            if self._panel:
                d.rounded_rectangle(pill_box, radius=pill_r, fill=self._category_colour(ctx.theme) + (pill_a,))
                draw_spaced(d, (x0 + pad_h + pbx - px0, y0 + pad_v + pby - py0), self._badge, badge_font, (255, 255, 255, pill_a), ctx.theme.caps_tracking)
            else:
                draw_spaced(d, (x0 + pad_h - px0, y0 + pad_v - py0), self._badge, badge_font, self._style.accent(ctx.theme) + (round(255 * amount),), ctx.theme.caps_tracking)
        if self._country:
            cx = x0 + pad_h + (pill_w + gap_c if self._badge else 0) - px0
            cy = y0 + pad_v + (round((pill_h - country_font.size) / 2) if self._badge else 0) - py0
            draw_spaced(d, (cx, cy), self._country.upper(), country_font, self._style.accent(ctx.theme) + (round(255 * amount),), ctx.theme.caps_tracking)

    def _paint_patch(self, frame_size: tuple[int, int], ctx: Ctx, amount: float) -> ImagePatch:
        if frame_size[0] <= 0 or frame_size[1] <= 0 or ctx.theme.reference_width <= 0:
            return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, frame_size)
        box, fonts, dims, lines = self._layout(frame_size, ctx)
        x0, y0, x1, y1 = box
        badge_font, country_font, detail_font = fonts
        _, pill_h, _, _, pad_h, pad_v, gap_v, line_h = dims
        k = frame_size[0] / ctx.theme.reference_width
        rule_w = max(1, round(ctx.theme.rule_weight * k))
        pad = rule_w + 4
        px0, py0 = max(0, math.floor(x0) - pad), max(0, math.floor(y0) - pad)
        px1, py1 = min(frame_size[0], math.ceil(x1) + pad), min(frame_size[1], math.ceil(y1) + pad)
        if px1 <= px0 or py1 <= py0:
            return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, frame_size)
        card_layer = Image.new("RGBA", (px1 - px0, py1 - py0), (0, 0, 0, 0))
        d = ImageDraw.Draw(card_layer)
        gap_c = self._spacing(k, bool(lines))[4]
        self._draw_chrome(d, (px0, py0), box, dims, country_font, badge_font, k, rule_w, amount, ctx, gap_c)
        cur_y = y0 + pad_v + pill_h + gap_v - py0
        use_panel = self._panel and ctx.theme.panel_opacity > 0.0
        text_col = self._style.ink(ctx.theme) if use_panel else ctx.theme.text
        stroke_kwargs = {} if use_panel else {"stroke_width": max(1, round(2 * k)), "stroke_fill": ctx.theme.stroke + (round(255 * amount),)}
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
