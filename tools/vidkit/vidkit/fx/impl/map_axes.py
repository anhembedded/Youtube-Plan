"""Graticule ticks and the scale bar of MapPlate, kept above the subtitle band (VK-72, EPIC-018H)."""
from __future__ import annotations

import math

from PIL import ImageDraw

from vidkit.core import Ctx

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced
from .map_marks import format_latitude, format_longitude, tidy_lat_label
from .map_vellum import draw_vellum_scale_bar

__all__ = ["draw_graticules", "draw_scale_bar", "km_per_pixel_x"]

Box = tuple[float, float, float, float]
Window = tuple[float, float, float, float]


def km_per_pixel_x(window: Window, box: Box) -> float:
    """Pixels of the box that are one kilometre along a parallel at the middle latitude of the window.

    >>> round(km_per_pixel_x((100.0, 101.0, 0.0, 1.0), (0, 0, 111, 111)), 2)
    1.0
    """
    lon0, lon1, lat0, lat1 = window
    return (box[2] - box[0]) / (lon1 - lon0) / (111.32 * math.cos(math.radians((lat0 + lat1) / 2)))


def draw_graticules(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, window: Window, box: Box, a: float, k: float, inside: bool = False,
                    left_inset: float = 0.0) -> None:
    """Degree ticks and labels along the box. `inside` (a map that fills the frame) puts them just inside the top and left edges; otherwise longitudes go under the box and
    latitudes left of it.

    >>> draw_graticules.__name__
    'draw_graticules'
    """
    x0, y0, x1, y1 = box
    lon0, lon1, lat0, lat1 = window
    kx, ky = (x1 - x0) / (lon1 - lon0), (y1 - y0) / (lat1 - lat0)
    sans_f = ctx.fonts.load_role("sans", max(12, round(16 * k)))
    rule_c = style.coastline(ctx.theme) + (round(255 * a),)
    tick = max(4, round(6 * k))
    lon_step = next((s for s in (2, 4, 5, 10, 15, 20) if (lon1 - lon0) / s <= 10), 20)
    for lon in range(math.ceil(lon0), math.floor(lon1) + 1):
        if lon % lon_step == 0:
            gx = x0 + (lon - lon0) * kx
            if inside:
                d.line((gx, y0, gx, y0 + tick), fill=rule_c, width=1)
                if gx + 4.2 * sans_f.size < x1 and gx > x0 + 3.2 * sans_f.size:      # a label that would run off the frame or into the latitude column is left out
                    draw_spaced(d, (gx + max(3, round(4 * k)), y0 + max(4, round(6 * k))), format_longitude(lon), sans_f, rule_c, 0.0)
            else:
                d.line((gx, y1, gx, y1 + tick), fill=rule_c, width=1)
                draw_spaced(d, (gx - max(12, round(16 * k)), y1 + max(6, round(8 * k))), format_longitude(lon), sans_f, rule_c, 0.0)
    lat_step = next((s for s in (1, 3, 5, 10, 15) if (lat1 - lat0) / s <= 8), 15)
    for lat in range(math.ceil(lat0), math.floor(lat1) + 1):
        if lat % lat_step == 0:
            gy = y0 + (lat1 - lat) * ky
            if inside:
                axis = x0 + left_inset
                d.line((axis, gy, axis + tick, gy), fill=rule_c, width=1)
                if gy - y0 > 2.2 * sans_f.size:
                    draw_spaced(d, (axis + tick + max(4, round(6 * k)), gy - max(6, round(8 * k))), format_latitude(lat), sans_f, rule_c, 0.0)
                continue
            d.line((x0 - tick, gy, x0, gy), fill=rule_c, width=1)
            if style.tidy_ticks():
                tidy_lat_label(d, ctx, x0, gy, format_latitude(lat), rule_c, k)
            else:
                draw_spaced(d, (x0 - max(36, round(46 * k)), gy - max(6, round(8 * k))), format_latitude(lat), sans_f, rule_c, 0.0)


def _nice_km(window: Window, box: Box) -> int:
    """The largest round length (25 to 1000 km) of one bar part for which the whole four-part bar is at most a quarter of the box width."""
    room = (box[2] - box[0]) * 0.25 / km_per_pixel_x(window, box) / 4
    return max((v for v in (25, 50, 100, 200, 250, 500, 1000) if v <= room), default=25)


def draw_scale_bar(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, window: Window, box: Box, a: float, k: float, floor_y: float | None = None,
                   adaptive: bool = False, inside: bool = False) -> None:
    """A four-part scale bar in kilometres at the foot of the box; `floor_y` (the top of the subtitle band minus the room the numbers need) lifts it so it never sits under
    the subtitles. `adaptive` (a filled map, whose scale changes during a descent) picks a round part length that keeps the bar a quarter of the box wide.

    >>> draw_scale_bar.__name__
    'draw_scale_bar'
    """
    x0, y0, x1, y1 = box
    lon0, lon1, lat0, lat1 = window
    km_px = km_per_pixel_x(window, box)
    if style.textured_relief():
        return draw_vellum_scale_bar(d, ctx, style, window, box, km_px, a, k)
    seg_km = _nice_km(window, box) if adaptive else (100 if (lon1 - lon0) > 15 else 50)
    dark = style.tidy_ticks()
    sx = x0 + (x1 - x0 - 4 * seg_km * km_px) * 0.56 if dark and (lon1 - lon0) > 15 else x0 + ((x1 - x0) * 0.09 if inside else max(20, round(30 * k)))
    sy = y1 - max(30, round(42 * k))
    if floor_y is not None:
        sy = min(sy, floor_y)
    bar_c = (style.coastline(ctx.theme) if dark else style.ink(ctx.theme)) + (round(225 * a),)
    for i in range(4):
        x_a, x_b = sx + i * seg_km * km_px, sx + (i + 1) * seg_km * km_px
        fill = bar_c if i % 2 == 0 else style.sea_fill(ctx.theme) + (round(240 * a),)
        d.rectangle((x_a, sy, x_b, sy + max(6, round(8 * k))), fill=fill, outline=bar_c, width=1)
    sans_f = ctx.fonts.load_role("sans", max(11, round(14 * k)))
    ink_c = bar_c if dark else style.ink(ctx.theme) + (round(255 * a),)
    ty = sy + max(8, round(12 * k))
    draw_spaced(d, (sx - 4, ty), "0", sans_f, ink_c, 0.0)
    draw_spaced(d, (sx + 2 * seg_km * km_px - 8, ty), f"{2 * seg_km}", sans_f, ink_c, 0.0)
    draw_spaced(d, (sx + 4 * seg_km * km_px - 14, ty), f"{4 * seg_km} km", sans_f, ink_c, 0.0)
