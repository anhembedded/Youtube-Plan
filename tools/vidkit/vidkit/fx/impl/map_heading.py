"""The figure number, title, subtitle and footer of a MapPlate (VK-72)."""
from __future__ import annotations

from PIL import ImageDraw

from vidkit.core import Ctx, Rect

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, measure_spaced, wrap_text
from .map_marks import label_font, tier_spec

__all__ = ["draw_heading", "heading_rects", "places_rects"]


def places_rects(places: tuple, to_xy, ctx: Ctx, style: MapStyle, k: float, label_scale: float) -> list[tuple[str, Rect]]:
    """Calculates bounding rects for map place labels."""
    if not places:
        return []
    kl = k * label_scale
    gap, rects, out = max(8, round(12 * kl)), [], []
    for p in places:
        font = label_font(ctx, p["tier"], kl)
        px, py = to_xy(p["lon"], p["lat"])
        tw = measure_spaced(p["name"].upper(), font, tier_spec(p["tier"])[1])
        side = p["side"]
        if style.tidy_ticks() and side in ("above", "below", "right"):
            if side == "right":
                x, y = px + gap, py - max(6, round(8 * kl))
            elif side == "above":
                x, y = px - tw / 2, py - gap - font.size
            else:
                x, y = px - tw / 2, py + gap
        else:
            x = px + gap if side in ("l", "left") else px - gap - tw
            y = py - max(6, round(8 * kl))
        if p["tier"] == "sea":
            x, y = px - tw / 2, py - font.size / 2
        for _ in range(8):
            if not any(x < r[2] and r[0] < x + tw and y < r[3] and r[1] < y + font.size for r in rects):
                break
            y += font.size + 2
        rects.append((x, y, x + tw, y + font.size))
        out.append((p["name"], Rect(x, y, x + tw, y + font.size)))
    return out


def heading_rects(ctx: Ctx, texts: tuple[str, str, str, str], size: tuple[int, int], head: tuple[int, int], footer_y: int, k: float) -> list[tuple[str, Rect]]:
    """Calculates bounding rects for fig, title, subtitle and footer watermark."""
    fig, title, subtitle, footer = texts
    w, h = size
    head_x, head_y = head
    rects: list[tuple[str, Rect]] = []
    if fig:
        fig_f = ctx.fonts.load_role("sans_bold", max(16, round(20 * k)))
        tw = measure_spaced(fig.upper(), fig_f, ctx.theme.caps_tracking)
        rects.append((fig, Rect(head_x, head_y, head_x + tw, head_y + fig_f.size)))
    if footer:
        foot_f = ctx.fonts.load_role("sans_bold", max(12, round(16 * k)))
        tw = measure_spaced(footer.upper(), foot_f, 0.15)
        fx = round(w * 0.94) - tw
        rects.append((footer, Rect(fx, footer_y, fx + tw, footer_y + foot_f.size)))
    return rects


def draw_heading(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, texts: tuple[str, str, str, str], size: tuple[int, int], head: tuple[int, int], room: int,
                 footer_y: int, a: float, k: float) -> None:
    """The heading lines from `head` down (figure label, title, subtitle) in a column `room` pixels wide, and the footer right-aligned at `footer_y`.

    >>> draw_heading.__name__
    'draw_heading'
    """
    fig, title, subtitle, footer = texts
    w, h = size
    head_x, head_y = head
    if fig:
        fig_f = ctx.fonts.load_role("sans_bold", max(16, round(20 * k)))
        draw_spaced(d, (head_x, head_y), fig.upper(), fig_f, style.eyebrow(ctx.theme) + (round(255 * a),), ctx.theme.caps_tracking)
        head_y += max(20, round(26 * k))
    if title:
        title_f = ctx.fonts.load_role("serif_semibold", max(40 if h > w else 28, round(36 * k)))
        for line in wrap_text(title, title_f, room):
            d.text((head_x, head_y), line, font=title_f, fill=style.ink(ctx.theme) + (round(255 * a),), anchor="lt")
            head_y += round(title_f.size * 1.35)
    if subtitle:
        sub_f = ctx.fonts.load_role("serif", max(16, round(20 * k)))
        for line in wrap_text(subtitle, sub_f, room):
            d.text((head_x, head_y), line, font=sub_f, fill=style.coastline(ctx.theme) + (round(255 * a),), anchor="lt")
            head_y += round(sub_f.size * 1.35)
    if footer:
        foot_f = ctx.fonts.load_role("sans_bold", max(12, round(16 * k)))
        draw_spaced(d, (round(w * 0.94) - measure_spaced(footer.upper(), foot_f, 0.15), footer_y), footer.upper(), foot_f, style.coastline(ctx.theme) + (round(255 * a),), 0.15)
