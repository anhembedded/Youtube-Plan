"""Stateless drawing helpers of MapPlate: place tiers, sea depth, faint grid, tidy latitude ticks and the route legend (EPIC-018G, D-147)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw

from vidkit.core import Ctx

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, measure_spaced

__all__ = ["TIER_NAMES", "draw_borders", "draw_curved_route", "draw_dashed_border", "draw_place", "format_latitude", "format_longitude", "tier_spec", "draw_route_label", "label_font", "paint_grid", "paint_sea", "tidy_lat_label"]

# (tier, font size at the reference width, letter tracking, marker radius at the reference width; 0 = no marker)
_ROWS = (("major", 18, 0.12, 6), ("minor", 15, 0.10, 3), ("sea", 18, 0.34, 0))
TIER_NAMES = ("major", "minor", "sea")


def tier_spec(tier: str) -> tuple[int, float, int]:
    """Font size, letter tracking and marker radius of a place tier.

    >>> tier_spec("sea")
    (18, 0.34, 0)
    """
    return next((size, track, radius) for name, size, track, radius in _ROWS if name == tier)


def label_font(ctx: Ctx, tier: str, k: float):
    """The font of a place tier, scaled to the frame.

    >>> tier_spec("minor")[0]
    15
    """
    return ctx.fonts.load_role("serif_semibold" if tier == "major" else "serif", max(13, round(tier_spec(tier)[0] * k)))


def paint_sea(layer: Image.Image, box: tuple[float, float, float, float], style: MapStyle, ctx: Ctx, a: float) -> None:
    """Add a soft vertical glow to the sea for styles that opt in.

    >>> paint_sea.__name__
    'paint_sea'
    """
    x0, y0, x1, y1 = (round(v) for v in box)
    glow = style.sea_glow(ctx.theme)
    if glow is not None and x1 - x0 > 8 and y1 - y0 > 8:
        gx0, gy0, gx1, gy1 = x0 + 2, y0 + 2, x1 - 1, y1 - 1
        base = Image.new("RGB", (gx1 - gx0, gy1 - gy0), style.sea_fill(ctx.theme))
        top = Image.new("RGB", base.size, glow)
        mask = Image.linear_gradient("L").resize(base.size).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        grad = Image.composite(top, base, mask).convert("RGBA")
        grad.putalpha(round(255 * a))
        layer.paste(grad, (gx0, gy0))


def paint_grid(layer: Image.Image, box: tuple[float, float, float, float], window: tuple[float, float, float, float],
               style: MapStyle, ctx: Ctx, a: float) -> None:
    """Composite the coordinate lines over land and sea without changing the map's opacity."""
    if style.grid_alpha() <= 0:
        return
    x0, y0, x1, y1 = (round(v) for v in box)
    grid = Image.new("RGBA", layer.size)
    d = ImageDraw.Draw(grid)
    lon0, lon1, lat0, lat1 = window
    col = style.coastline(ctx.theme) + (round(255 * a * style.grid_alpha()),)
    kx, ky = (x1 - x0) / (lon1 - lon0), (y1 - y0) / (lat1 - lat0)
    lon_step, lat_step = (4 if (lon1 - lon0) > 15 else 2), (3 if (lat1 - lat0) > 10 else 1)
    for lon in range(math.ceil(lon0), math.floor(lon1) + 1):
        if lon % lon_step == 0:
            d.line((x0 + (lon - lon0) * kx, y0, x0 + (lon - lon0) * kx, y1), fill=col, width=1)
    for lat in range(math.ceil(lat0), math.floor(lat1) + 1):
        if lat % lat_step == 0:
            d.line((x0, y0 + (lat1 - lat) * ky, x1, y0 + (lat1 - lat) * ky), fill=col, width=1)
    opacity = layer.getchannel("A")
    layer.alpha_composite(grid)
    layer.putalpha(opacity)


def format_longitude(lon: float) -> str:
    """A longitude as a degree label named by its hemisphere (VK-72): east is `E`, west is `W`, the prime meridian has none.

    >>> format_longitude(108), format_longitude(-77), format_longitude(0)
    ('108°E', '77°W', '0°')
    """
    return "%d°%s" % (abs(lon), "E" if lon > 0 else "W") if lon else "0°"


def format_latitude(lat: float) -> str:
    """A latitude as a degree label named by its hemisphere (VK-72): north is `N`, south is `S`, the equator has none.

    >>> format_latitude(20), format_latitude(-12), format_latitude(0)
    ('20°N', '12°S', '0°')
    """
    return "%d°%s" % (abs(lat), "N" if lat > 0 else "S") if lat else "0°"


def tidy_lat_label(d: ImageDraw.ImageDraw, ctx: Ctx, x0: float, gy: float, text: str, colour, k: float) -> None:
    """A latitude number right-aligned against its tick, so it is never cut by the plate edge.

    >>> tidy_lat_label.__name__
    'tidy_lat_label'
    """
    font = ctx.fonts.load_role("sans", max(12, round(15 * k)))
    tick = max(4, round(6 * k))
    tw = measure_spaced(text, font, 0.0)
    lx = max(round(62 * k), x0 - tick - max(4, round(6 * k)) - tw)
    draw_spaced(d, (lx, gy - max(6, round(8 * k))), text, font, colour, 0.0)


def _draw_dark_sea(d: ImageDraw.ImageDraw, ctx: Ctx, upper: str, xy: tuple[float, float], a: float, k: float) -> None:
    lines = [ln.strip() for ln in upper.split("\n") if ln.strip()]
    is_focal = len(lines) > 1 or "VỊNH" in upper or "GULF" in upper
    role = "serif_semibold" if is_focal else "serif_italic"
    try:
        f = ctx.fonts.load_role(role, max(14, round((19 if is_focal else 18) * k)))
    except Exception:
        f = label_font(ctx, "sea", k)
    col = (242, 208, 136, round(245 * a)) if is_focal else (136, 154, 172, round(185 * a))
    trk, lh = (0.20 if is_focal else 0.32), round(f.size * 1.18)
    top_y = xy[1] - (lh * len(lines)) / 2
    for idx, ln in enumerate(lines):
        draw_spaced(d, (xy[0] - measure_spaced(ln, f, trk) / 2, top_y + idx * lh), ln, f, col, trk)


def _draw_dark_place(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, p: dict, rect: tuple[float, float, float, float],
                     xy: tuple[float, float], a: float, k: float) -> None:
    name_raw, upper, tier = p["name"].strip(), p["name"].strip().upper(), p["tier"]
    if not name_raw:
        r = max(3, round(4 * k))
        for rr, alp in ((round(15 * k), 115), (round(9 * k), 190)):
            d.ellipse((xy[0] - rr, xy[1] - rr, xy[0] + rr, xy[1] + rr), outline=(242, 202, 118, round(alp * a)), width=max(1, round(1.5 * k)))
        return d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=(248, 214, 132, round(255 * a)))
    if upper in ("VIỆT NAM", "VIETNAM"):
        f = ctx.fonts.load_role("sans_bold", max(13, round(16 * k)))
        return draw_spaced(d, (xy[0] - measure_spaced(upper, f, 0.22) / 2, xy[1] - f.size / 2), upper, f, (218, 198, 158, round(230 * a)), 0.22)
    if tier == "sea":
        return _draw_dark_sea(d, ctx, upper, xy, a, k)
    if any(k_w in upper for k_w in ("HOÀNG SA", "TRƯỜNG SA", "PARACEL", "SPRATLY")):
        r = max(3, round(4 * k))
        d.polygon([(xy[0], xy[1] - r), (xy[0] + r, xy[1]), (xy[0], xy[1] + r), (xy[0] - r, xy[1])], fill=(218, 176, 92, round(235 * a)))
        d.ellipse((xy[0] - 9 * k, xy[1] + 2 * k, xy[0] - 6 * k, xy[1] + 5 * k), fill=(196, 154, 70, round(195 * a)))
        d.ellipse((xy[0] + 6 * k, xy[1] - 4 * k, xy[0] + 9 * k, xy[1] - 1 * k), fill=(196, 154, 70, round(195 * a)))
        f = ctx.fonts.load_role("sans_bold", max(12, round(13.5 * k)))
        return draw_spaced(d, (rect[0], rect[1]), upper, f, (208, 194, 166, round(230 * a)), 0.12)
    if upper in ("HẢI NAM", "HAINAN"):
        r = max(3, round(4 * k))
        d.polygon([(xy[0], xy[1] - r), (xy[0] + r, xy[1]), (xy[0], xy[1] + r), (xy[0] - r, xy[1])], fill=(196, 154, 70, round(220 * a)))
        f = ctx.fonts.load_role("sans_bold", max(12, round(13.5 * k)))
        return draw_spaced(d, (rect[0], rect[1]), upper, f, (194, 184, 166, round(225 * a)), 0.14)
    if tier == "minor":
        r = max(3, round(3.5 * k))
        d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=(24, 28, 34, round(255 * a)), outline=(196, 154, 70, round(215 * a)), width=max(1, round(2 * k)))
        f = ctx.fonts.load_role("sans", max(12, round(14 * k)))
        return draw_spaced(d, (rect[0], rect[1]), name_raw, f, (202, 198, 190, round(215 * a)), 0.04)
    ro, ri = max(5, round(6.5 * k)), max(2, round(2.5 * k))
    d.ellipse((xy[0] - ro, xy[1] - ro, xy[0] + ro, xy[1] + ro), outline=(242, 202, 118, round(220 * a)), width=max(1, round(2 * k)))
    d.ellipse((xy[0] - ri, xy[1] - ri, xy[0] + ri, xy[1] + ri), fill=(248, 214, 132, round(255 * a)))
    f = ctx.fonts.load_role("sans_bold", max(13, round(15.5 * k)))
    draw_spaced(d, (rect[0], rect[1]), upper, f, (218, 208, 188, round(235 * a)), 0.16)


def _draw_vellum_place(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, p: dict, rect: tuple[float, float, float, float],
                       xy: tuple[float, float], a: float, k: float) -> None:
    tier, name = p["tier"], p["name"].strip()
    kv = min(k, d.im.size[1] / ctx.theme.reference_width) if hasattr(d, "im") and d.im is not None else k
    if name:
        if tier == "major":
            ro, ri = max(5, round(9 * kv)), max(3, round(4 * kv))
            d.ellipse((xy[0] - ro, xy[1] - ro, xy[0] + ro, xy[1] + ro), fill=(248, 238, 214, round(255 * a)), outline=style.eyebrow(ctx.theme) + (round(255 * a),), width=max(2, round(2.5 * kv)))
            d.ellipse((xy[0] - ri, xy[1] - ri, xy[0] + ri, xy[1] + ri), fill=style.ink(ctx.theme) + (round(255 * a),))
        elif tier == "minor":
            ri = max(3, round(4.5 * kv))
            d.ellipse((xy[0] - ri, xy[1] - ri, xy[0] + ri, xy[1] + ri), fill=style.ink(ctx.theme) + (round(255 * a),))
    halo = style.land_fill(ctx.theme) + (round(235 * a),)
    col = (style.coastline(ctx.theme) if tier == "sea" else style.ink(ctx.theme)) + (round(250 * a),)
    hf = ctx.fonts.load_role("sans_bold", max(12, round(16 * kv)))
    cx, cy = (rect[0] + rect[2]) / 2, rect[1]
    for ln in name.upper().split("\n"):
        tw = d.textlength(ln, font=hf)
        d.text((cx - tw / 2, cy), ln, font=hf, fill=col, stroke_width=max(2, round(3 * kv)), stroke_fill=halo)
        cy += round(hf.size * 1.15)
    if p.get("note"):
        nf = ctx.fonts.load_role("serif_italic", max(11, round(15 * kv)))
        for ln in p["note"].split("\n"):
            tw = d.textlength(ln, font=nf)
            d.text((cx - tw / 2, cy + round(2 * kv)), ln, font=nf, fill=style.coastline(ctx.theme) + (round(240 * a),), stroke_width=max(1, round(2 * kv)), stroke_fill=halo)
            cy += round(nf.size * 1.12)


def draw_place(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, p: dict, rect: tuple[float, float, float, float],
               xy: tuple[float, float], a: float, k: float) -> None:
    """One place: a major place has a bronze dot and bright ivory name, a minor place a small dot and a dimmer name, a sea has no dot and a wide-spaced dim name.

    >>> tier_spec("major")[2] > tier_spec("minor")[2]
    True
    """
    if style is not None and style.tidy_ticks():
        _draw_dark_place(d, ctx, style, p, rect, xy, a, k)
        return
    if style is not None and style.textured_relief():
        _draw_vellum_place(d, ctx, style, p, rect, xy, a, k)
        return
    tier = p["tier"]
    _, track, radius = tier_spec(tier)
    ink = style.ink(ctx.theme)
    rw = max(1, round(ctx.theme.rule_weight * k))
    if radius and p["name"]:
        r = max(3, round(radius * k))
        fill = ctx.theme.accent if tier == "major" else style.coastline(ctx.theme)
        d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=fill + (round(255 * a),), outline=ink + (round(255 * a),), width=rw if tier == "major" else 1)
    alpha = {"major": 255, "minor": 215, "sea": 195}[tier]
    colour = (style.coastline(ctx.theme) if tier == "sea" else ink) + (round(alpha * a),)
    draw_spaced(d, (rect[0], rect[1]), p["name"].upper(), label_font(ctx, tier, k), colour, track)


def draw_route_label(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, text: str, a_xy: tuple[float, float], b_xy: tuple[float, float],
                     a: float, k: float) -> None:
    """The legend of the dashed link, centred on its middle and set above it, so the line reads as a diagram and not as a route.

    >>> draw_route_label(ImageDraw.Draw(Image.new("RGBA", (2, 2))), None, None, "", (0, 0), (1, 1), 1.0, 1.0)
    """
    if not text:
        return
    font = ctx.fonts.load_role("sans_bold", max(12, round(14 * k)))
    label = text.upper()
    w = measure_spaced(label, font, 0.12)
    mx, my = (a_xy[0] + b_xy[0]) / 2, (a_xy[1] + b_xy[1]) / 2
    ly = my - max(18, round(24 * k))
    if style is not None and style.tidy_ticks():
        pad_x, pad_y = max(6, round(9 * k)), max(3, round(5 * k))
        pill = (mx - w / 2 - pad_x, ly - pad_y, mx + w / 2 + pad_x, ly + font.size + pad_y)
        d.rounded_rectangle(pill, radius=4, fill=(18, 23, 30, round(225 * a)), outline=style.coastline(ctx.theme) + (round(145 * a),), width=1)
    draw_spaced(d, (mx - w / 2, ly), label, font, style.route(ctx.theme) + (round(245 * a),), 0.12)


def draw_curved_route(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, text: str, p1: tuple[float, float], p2: tuple[float, float],
                      a: float, k: float, rw: int) -> None:
    """Curved schematic radio/signal arc with origin rings, arrowhead and pill legend for DarkMapStyle.

    >>> draw_curved_route.__name__
    'draw_curved_route'
    """
    route_c = style.route(ctx.theme) + (round(255 * a),)
    ctrl = ((p1[0] + p2[0]) / 2 - 12 * k, (p1[1] + p2[1]) / 2 + 44 * k)
    bez = lambda u: ((1 - u) ** 2 * p1[0] + 2 * (1 - u) * u * ctrl[0] + u ** 2 * p2[0],
                     (1 - u) ** 2 * p1[1] + 2 * (1 - u) * u * ctrl[1] + u ** 2 * p2[1])
    for rr, alp in ((round(13 * k), 75), (round(7 * k), 145)):
        d.ellipse((p1[0] - rr, p1[1] - rr, p1[0] + rr, p1[1] + rr), outline=style.route(ctx.theme) + (round(alp * a),), width=1)
    d.ellipse((p1[0] - 3, p1[1] - 3, p1[0] + 3, p1[1] + 3), fill=route_c)
    steps = 40
    for s_i in range(0, steps - 2, 2):
        q1, q2 = bez(s_i / steps), bez((s_i + 1.15) / steps)
        d.line((q1[0], q1[1], q2[0], q2[1]), fill=route_c, width=max(2, rw))
    qt, qp = bez(0.97), bez(0.91)
    ang, al = math.atan2(qt[1] - qp[1], qt[0] - qp[0]), max(8, round(10 * k))
    d.polygon([qt, (qt[0] - al * math.cos(ang - 0.45), qt[1] - al * math.sin(ang - 0.45)),
               (qt[0] - al * math.cos(ang + 0.45), qt[1] - al * math.sin(ang + 0.45))], fill=route_c)
    mid = bez(0.52)
    draw_route_label(d, ctx, style, text, (mid[0] - 10, mid[1]), (mid[0] + 10, mid[1]), a, k)


def draw_dashed_border(d: ImageDraw.ImageDraw, pts: list[tuple[float, float]], fill: tuple[int, ...],
                       width: int, dash_px: float = 14.0, gap_px: float = 10.0) -> None:
    """Draw a uniform pixel-length dashed polyline across vertex-sparse GeoJSON boundaries.

    >>> draw_dashed_border.__name__
    'draw_dashed_border'
    """
    period = dash_px + gap_px
    acc = 0.0
    for p1, p2 in zip(pts, pts[1:]):
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        seg = math.hypot(dx, dy)
        if seg < 1e-3:
            continue
        ux, uy = dx / seg, dy / seg
        pos = 0.0
        while pos + 1e-4 < seg:
            phase = acc % period
            if phase < dash_px - 1e-4:
                take = min(dash_px - phase, seg - pos)
                d.line((p1[0] + ux * pos, p1[1] + uy * pos,
                        p1[0] + ux * (pos + take), p1[1] + uy * (pos + take)), fill=fill, width=width)
            else:
                take = min(period - phase if phase < period - 1e-4 else period, seg - pos)
            pos += max(take, 1e-4)
            acc += max(take, 1e-4)


def draw_borders(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, map_source, dataset: str,
                 window: tuple[float, float, float, float], to_xy, a: float, k: float,
                 border_colour: tuple[int, int, int] | None, border_width: float | None) -> None:
    """Render reference/disputed borders for `MapPlate` matching `Dark`, `Glass`, `Paper`, or `Vellum` styling.

    >>> draw_borders.__name__
    'draw_borders'
    """
    lon0, lon1, lat0, lat1 = window
    rw, dark, vellum = max(1, round(ctx.theme.rule_weight * k)), style.tidy_ticks(), style.textured_relief()
    default_col = (212, 200, 176, round(190 * a)) if dark else ((132, 114, 88, round(155 * a)) if vellum else style.ink(ctx.theme) + (round(220 * a),))
    b_col = (border_colour + (round(220 * a),) if border_colour is not None else default_col)
    bw = max(1, round(border_width * k)) if border_width is not None else (max(2, round(2.2 * k)) if dark else (max(1, round(k)) if vellum else rw))
    for feat in map_source.features(dataset):
        geom = feat.get("geometry") or {}
        lines = geom.get("coordinates", []) if geom.get("type") == "MultiLineString" else [geom.get("coordinates", [])]
        for line in lines:
            pts = [to_xy(c[0], c[1]) for c in line if lon0 - 1 < c[0] < lon1 + 1 and lat0 - 1 < c[1] < lat1 + 1]
            if len(pts) <= 1:
                continue
            if dark or vellum:
                draw_dashed_border(d, pts, b_col, bw, max(4.0, 5.0 * k) if vellum else max(10.0, 14.0 * k), max(5.0, 6.0 * k) if vellum else max(7.0, 9.0 * k))
            else:
                d.line(pts, fill=b_col, width=bw)
