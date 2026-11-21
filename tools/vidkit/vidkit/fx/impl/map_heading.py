"""The figure number, title, subtitle and footer of a MapPlate (VK-72)."""
from __future__ import annotations

from PIL import ImageDraw

from vidkit.core import Ctx

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, measure_spaced, wrap_text

__all__ = ["draw_heading"]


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
