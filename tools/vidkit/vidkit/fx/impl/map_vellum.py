"""Antique vellum parchment cartography surface with sculpted ridged highlands, coastal drop-shadow, compass scale, and legend (VK-90)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None

from vidkit.core import Ctx, MapSource

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, measure_spaced

__all__ = ["draw_vellum_legend", "draw_vellum_scale_bar", "paint_vellum_chart"]


def _vellum_rings(map_source: MapSource, window: tuple[float, float, float, float],
                  mw: int, mh: int, land_dataset: str) -> tuple[list[list[tuple[float, float]]], list[list[tuple[float, float]]]]:
    lon0, lon1, lat0, lat1 = window
    kx, ky = mw / max(lon1 - lon0, 1e-6), mh / max(lat1 - lat0, 1e-6)
    outers, holes = [], []
    for feat in map_source.features(land_dataset):
        geom = feat.get("geometry") or {}
        gtype, raw = geom.get("type"), geom.get("coordinates") or []
        if gtype not in ("Polygon", "MultiPolygon"):
            continue
        polys = [raw] if gtype == "Polygon" else raw
        for poly in polys:
            if not poly or not poly[0]:
                continue
            xs = [c[0] for c in poly[0]]
            if max(xs) < lon0 - 4 or min(xs) > lon1 + 4:
                continue
            pts = [((c[0] - lon0) * kx, (lat1 - c[1]) * ky) for c in poly[0]]
            if len(pts) > 2:
                outers.append(pts)
                for hole in poly[1:]:
                    if len(hole) > 2:
                        holes.append([((c[0] - lon0) * kx, (lat1 - c[1]) * ky) for c in hole])
    return outers, holes


def _ridged_fbm(mh: int, mw: int) -> "np.ndarray":
    rng = np.random.default_rng(19)
    total = np.zeros((mh, mw), dtype=np.float32)
    amp = 0.55
    for grid in (18, 36, 72, 144, 288):
        gw, gh = max(6, grid), max(4, round(grid * mh / max(1, mw)))
        up = cv2.resize(rng.uniform(-1.0, 1.0, (gh, gw)).astype(np.float32), (mw, mh), interpolation=cv2.INTER_CUBIC)
        total += ((1.0 - np.abs(up)) ** 2) * amp
        amp *= 0.52
    return (total - total.min()) / max(1e-5, float(total.max() - total.min()))


def _paint_cv_surface(mask_im: Image.Image, style: MapStyle, ctx: Ctx, mw: int, mh: int) -> Image.Image:
    land_m = np.asarray(mask_im, dtype=np.uint8)
    dist_o = cv2.distanceTransform((land_m == 0).astype(np.uint8), cv2.DIST_L2, 5)
    dist_l = cv2.distanceTransform((land_m > 0).astype(np.uint8), cv2.DIST_L2, 5)
    ridges = _ridged_fbm(mh, mw)
    elev = cv2.GaussianBlur(np.minimum(dist_l / max(14.0, min(mw, mh) * 0.14), 1.0), (13, 13), 0)
    gx = cv2.Sobel(ridges * elev, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(ridges * elev, cv2.CV_32F, 0, 1, ksize=3)
    sh = -(gx * 0.65 + gy * 0.75)
    sea_rgb = np.array(style.sea_fill(ctx.theme), dtype=np.float32)
    land_rgb = np.array(style.land_fill(ctx.theme), dtype=np.float32)
    ocean = sea_rgb + np.exp(-dist_o / 26.0)[:, :, None] * np.array([-26.0, -25.0, -22.0])
    relief = (ridges * elev)[:, :, None] * 60.0 - np.clip(sh, -1.0, 1.0)[:, :, None] * 28.0
    land = land_rgb - np.maximum(0.0, relief) * np.array([0.82, 1.0, 1.28])
    grain = np.random.default_rng(99).normal(0.0, 1.7, (mh, mw, 1)).astype(np.float32)
    comp = np.where((land_m > 0)[:, :, None], land, ocean) + grain
    xv = np.linspace(-1.0, 1.0, mw)[None, :, None]
    yv = np.linspace(-1.0, 1.0, mh)[:, None, None]
    vign = np.clip((xv * xv * 0.55 + yv * yv * 0.75) * 0.14, 0.0, 0.22)
    comp = comp * (1.0 - vign) + np.array([185.0, 162.0, 128.0]) * (vign * 0.25)
    return Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8), "RGB").convert("RGBA")


def _paint_pillow_surface(outers: list, holes: list, style: MapStyle, ctx: Ctx, mw: int, mh: int) -> Image.Image:
    surf = Image.new("RGBA", (mw, mh), style.sea_fill(ctx.theme) + (255,))
    sd = ImageDraw.Draw(surf)
    for pts in outers:
        sd.polygon(pts, fill=style.land_fill(ctx.theme) + (255,))
    for hpts in holes:
        sd.polygon(hpts, fill=style.sea_fill(ctx.theme) + (255,))
    return surf


def paint_vellum_chart(layer: Image.Image, box: tuple[float, float, float, float], window: tuple[float, float, float, float],
                       map_source: MapSource | None, style: MapStyle | None, ctx: Ctx | None, a: float, k: float,
                       land_dataset: str = "ne_50m_land.geojson") -> bool:
    """Render an antique vellum map surface with stone-olive ocean shadow and ridged highland shading when `style.textured_relief()` is enabled.

    >>> paint_vellum_chart(Image.new("RGBA", (10, 10)), (0, 0, 8, 8), (100, 110, 10, 20), None, None, None, 1.0, 1.0)
    False
    """
    if map_source is None or style is None or ctx is None or not style.textured_relief():
        return False
    ix0, iy0, ix1, iy1 = (round(v) for v in box)
    mw, mh = ix1 - ix0, iy1 - iy0
    if mw < 8 or mh < 8:
        return False
    outers, holes = _vellum_rings(map_source, window, mw, mh, land_dataset)
    if cv2 is not None and np is not None:
        mask = Image.new("L", (mw, mh), 0)
        md = ImageDraw.Draw(mask)
        for pts in outers:
            md.polygon(pts, fill=255)
        for hpts in holes:
            md.polygon(hpts, fill=0)
        surf = _paint_cv_surface(mask, style, ctx, mw, mh)
    else:
        surf = _paint_pillow_surface(outers, holes, style, ctx, mw, mh)
    sd = ImageDraw.Draw(surf)
    ink_col, rw = style.coastline(ctx.theme) + (225,), max(1, round(ctx.theme.rule_weight * k))
    for pts in outers + holes:
        sd.line(pts + [pts[0]], fill=ink_col, width=rw)
    if a < 1.0:
        surf.putalpha(round(255 * a))
    layer.alpha_composite(surf, dest=(max(ix0, 0), max(iy0, 0)), source=(max(-ix0, 0), max(-iy0, 0)))
    return True


def draw_vellum_scale_bar(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, window: tuple[float, float, float, float],
                          box: tuple[float, float, float, float], km_px: float, a: float, k: float) -> None:
    """Draw a compact antique 3-tick scale bar and `N` compass indicator at top-right.

    >>> draw_vellum_scale_bar.__name__
    'draw_vellum_scale_bar'
    """
    x0, y0, x1, y1 = box
    kv = min(k, (y1 - y0) / ctx.theme.reference_width) if (y1 - y0) > 0 else k
    max_km = max((v for v in (250, 500, 1000, 1500, 2000) if v * km_px <= (x1 - x0) * 0.20), default=250)
    sb_x1 = x1 - max(36, round(56 * kv))
    sb_x0 = sb_x1 - max(80.0, max_km * km_px)
    sb_y = y0 + max(42, round(68 * kv))
    ink = style.coastline(ctx.theme) + (round(235 * a),)
    halo = style.land_fill(ctx.theme) + (round(220 * a),)
    nf = ctx.fonts.load_role("serif_semibold", max(12, round(16 * kv)))
    nx = (sb_x0 + sb_x1) / 2
    d.text((nx - nf.size * 0.35, sb_y - max(24, round(36 * kv))), "N", font=nf, fill=ink, stroke_width=2, stroke_fill=halo)
    d.line((nx, sb_y - max(10, round(16 * kv)), nx, sb_y + max(6, round(10 * kv))), fill=ink, width=max(1, round(1.8 * kv)))
    d.line((sb_x0, sb_y, sb_x1, sb_y), fill=ink, width=max(1, round(2.0 * kv)))
    sf = ctx.fonts.load_role("sans", max(11, round(13 * kv)))
    for u, lbl in ((0.0, "0"), (0.5, f"{max_km // 2:,}"), (1.0, f"{max_km:,} km")):
        tx = sb_x0 + (sb_x1 - sb_x0) * u
        d.line((tx, sb_y - max(4, round(6 * kv)), tx, sb_y + max(4, round(6 * kv))), fill=ink, width=max(1, round(1.8 * kv)))
        tw = d.textlength(lbl, font=sf)
        d.text((tx - tw / 2, sb_y + max(7, round(11 * kv))), lbl, font=sf, fill=ink, stroke_width=2, stroke_fill=halo)


def _draw_legend_glyph(d: ImageDraw.ImageDraw, mode: str, sx0: float, sx1: float, ym: float, ink, gold, a: float, kv: float) -> None:
    if mode == "gold":
        d.line((sx0, ym, sx1, ym), fill=(76, 52, 16, round(210 * a)), width=max(4, round(6 * kv)))
        d.line((sx0, ym, sx1, ym), fill=gold, width=max(2, round(4.0 * kv)))
    elif mode == "dark":
        d.line((sx0, ym, sx1, ym), fill=ink, width=max(2, round(2.5 * kv)))
    elif mode == "dashed":
        for s in range(3):
            d.line((sx0 + (sx1 - sx0) * (s * 0.36), ym, sx0 + (sx1 - sx0) * min(1.0, s * 0.36 + 0.22), ym), fill=(152, 54, 42, round(235 * a)), width=max(2, round(2.2 * kv)))
    else:
        r, mx = max(7, round(11 * kv)), (sx0 + sx1) / 2
        d.ellipse((mx - r, ym - r, mx + r, ym + r), fill=(228, 170, 82, round(175 * a)), outline=(204, 146, 62, round(220 * a)))


def draw_vellum_legend(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, legend: tuple[dict, ...],
                       size: tuple[int, int], a: float, k: float) -> None:
    """Draw a compact bottom-right vellum legend card clear of center subtitles.

    >>> draw_vellum_legend.__name__
    'draw_vellum_legend'
    """
    if not legend:
        return
    w, h = size
    kv = min(k, h / ctx.theme.reference_width)
    lx0, lx1, ly1 = round(w * 0.72), round(w * 0.975), round(h * 0.935)
    row_h, top_pad, bot_pad = max(22, round(30 * kv)), max(44, round(54 * kv)), max(30, round(38 * kv))
    ly0 = ly1 - top_pad - len(legend) * row_h - bot_pad
    ink, gold = style.ink(ctx.theme) + (round(240 * a),), style.route(ctx.theme) + (round(250 * a),)
    d.rounded_rectangle((lx0, ly0, lx1, ly1), radius=max(4, round(8 * kv)),
                        fill=style.plate_fill(ctx.theme) + (round(244 * a),), outline=(162, 128, 68, round(235 * a)), width=max(1, round(2.0 * kv)))
    draw_spaced(d, (lx0 + round(20 * kv), ly0 + round(14 * kv)), "LEGEND", ctx.fonts.load_role("serif_semibold", max(13, round(18 * kv))), ink, 0.18)
    d.line((lx0 + round(20 * kv), ly0 + round(40 * kv), lx1 - round(20 * kv), ly0 + round(40 * kv)), fill=(192, 166, 118, round(220 * a)), width=1)
    lf = ctx.fonts.load_role("sans", max(11, round(14 * kv)))
    for i, item in enumerate(legend):
        ly = ly0 + top_pad + i * row_h
        _draw_legend_glyph(d, item["style"], lx0 + round(20 * kv), lx0 + round(72 * kv), ly + round(8 * kv), ink, gold, a, kv)
        d.text((lx0 + round(86 * kv), ly), item["label"], font=lf, fill=ink)
    d.text((lx0 + round(20 * kv), ly1 - round(26 * kv)), "Present-day geography for reference only.", font=ctx.fonts.load_role("serif_italic", max(10, round(13 * kv))), fill=style.coastline(ctx.theme) + (round(230 * a),))
