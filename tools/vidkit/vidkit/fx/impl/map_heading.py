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
        kv = min(k, 1.0) if style.textured_relief() else k
        font = label_font(ctx, p["tier"], kv * label_scale if style.textured_relief() else kl)
        px, py = to_xy(p["lon"], p["lat"])
        first_line = p["name"].upper().split("\n")[0]
        tw = measure_spaced(first_line, font, 0.0 if style.textured_relief() else tier_spec(p["tier"])[1])
        side = p["side"]
        if (style.tidy_ticks() or style.textured_relief()) and side in ("above", "below", "right"):
            if side == "right":
                x, y = px + gap, py - max(6, round(8 * kv * label_scale))
            elif side == "above":
                lines_n = len(p["name"].split("\n"))
                note_n = len([ln for ln in p.get("note", "").split("\n") if ln])
                h_est = lines_n * font.size * 1.1 + note_n * font.size * 0.92
                x, y = px - tw / 2, py - gap - h_est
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
    kv = min(k, h / ctx.theme.reference_width) if style.textured_relief() else k
    if fig:
        fig_f = ctx.fonts.load_role("sans_bold", max(16, round(20 * kv)))
        draw_spaced(d, (head_x, head_y), fig.upper(), fig_f, style.eyebrow(ctx.theme) + (round(255 * a),), ctx.theme.caps_tracking)
        head_y += max(20, round(26 * kv))
    if title:
        title_f = ctx.fonts.load_role("serif_semibold", max(40 if h > w else 28, round((52 if style.textured_relief() else 36) * kv)))
        for part in title.split("\n"):
            for line in wrap_text(part, title_f, room):
                d.text((head_x, head_y), line, font=title_f, fill=style.ink(ctx.theme) + (round(255 * a),), anchor="lt")
                head_y += round(title_f.size * 1.15 if style.textured_relief() else title_f.size * 1.35)
    if subtitle:
        sub_role = "serif_italic" if style.textured_relief() else "serif"
        sub_f = ctx.fonts.load_role(sub_role, max(16, round((19 if style.textured_relief() else 20) * kv)))
        for part in subtitle.split("\n"):
            for line in wrap_text(part, sub_f, room):
                d.text((head_x, head_y), line, font=sub_f, fill=style.coastline(ctx.theme) + (round(255 * a),), anchor="lt")
                head_y += round(sub_f.size * 1.3)
    if footer:
        foot_f = ctx.fonts.load_role("sans_bold", max(12, round(16 * k)))
        draw_spaced(d, (round(w * 0.94) - measure_spaced(footer.upper(), foot_f, 0.15), footer_y), footer.upper(), foot_f, style.coastline(ctx.theme) + (round(255 * a),), 0.15)
