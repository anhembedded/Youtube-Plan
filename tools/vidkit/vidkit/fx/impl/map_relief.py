""" Clean cartographic relief (Demo 1 plate) and 3K full-frame theater zoom + FX-18 comet pulse (Demo 2) for MapPlate (FX-08)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw, ImageFilter

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None

from vidkit.core import (
    CameraBox,
    CameraKey,
    Canvas,
    Ctx,
    CvCubicSampler,
    FocusCropPlanner,
    MapSource,
    Picture,
    PlannedCameraFactory,
    SmoothStep,
    Span,
)

from ..contracts.map_style import MapStyle
from ..models.track import Track
from .drawing import draw_spaced, measure_spaced
from .map_marks import draw_place, draw_route_label, format_latitude, format_longitude, label_font, tier_spec
from .track_animation import TrackAnimation

__all__ = ["draw_animated_curved_route", "draw_theater_frame", "paint_clean_dark_chart"]


def _land_polygons(map_source: MapSource, window: tuple[float, float, float, float],
                   mw: int, mh: int) -> list[list[tuple[float, float]]]:
    lon0, lon1, lat0, lat1 = window
    kx, ky = mw / (lon1 - lon0), mh / (lat1 - lat0)
    polys = []
    for feat in map_source.features("ne_50m_land.geojson"):
        geom = feat.get("geometry", {})
        raw = geom.get("coordinates", [])
        rings = raw if geom.get("type") == "MultiPolygon" else [raw]
        for poly in rings:
            ring = poly[0] if poly else []
            if not ring or max(c[0] for c in ring) < lon0 - 1 or min(c[0] for c in ring) > lon1 + 1:
                continue
            if max(c[1] for c in ring) < lat0 - 1 or min(c[1] for c in ring) > lat1 + 1:
                continue
            pts = [((c[0] - lon0) * kx, (lat1 - c[1]) * ky) for c in ring]
            if len(pts) > 2:
                polys.append(pts)
    return polys


def _hatch_land(sea: Image.Image, polys: list, mw: int, mh: int, k: float, rw: int) -> None:
    coast_glow, land_mask, land_layer = Image.new("RGBA", (mw, mh), (0, 0, 0, 0)), Image.new("L", (mw, mh), 0), Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
    cgd, lmd, lld = ImageDraw.Draw(coast_glow), ImageDraw.Draw(land_mask), ImageDraw.Draw(land_layer)
    for pts in polys:
        cgd.polygon(pts, outline=(196, 154, 70, 78), width=max(3, round(6 * k)))
        lmd.polygon(pts, fill=255)
        lld.polygon(pts, fill=(34, 39, 46, 255))
    sea.alpha_composite(coast_glow.filter(ImageFilter.GaussianBlur(radius=max(2, round(5 * k)))))
    sea.alpha_composite(land_layer)
    hatch = Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hatch)
    for off in range(-mh, mw + mh, max(6, round(9 * k))):
        hd.line((off, 0, off - mh, mh), fill=(196, 154, 70, 14), width=1)
    sea.paste(hatch, (0, 0), mask=land_mask)
    sd = ImageDraw.Draw(sea)
    for pts in polys:
        sd.line(pts + [pts[0]], fill=(218, 174, 88, 225), width=rw)


def paint_clean_dark_chart(layer: Image.Image, box: tuple[float, float, float, float], window: tuple[float, float, float, float],
                           map_source: MapSource | None, style: MapStyle, ctx: Ctx, a: float, k: float,
                           focal_lonlat: tuple[float, float] | None = None) -> bool:
    """Demo 1 recipe: deep slate sea gradient, soft Gaussian coastal glow, sleek dark land with diagonal hatching and golden Vietnam coast.

    >>> paint_clean_dark_chart(Image.new("RGBA", (10, 10)), (0, 0, 8, 8), (105, 110, 15, 20), None, None, None, 1.0, 1.0)
    False
    """
    if map_source is None or style is None or not style.tidy_ticks():
        return False
    ix0, iy0, ix1, iy1 = (round(v) for v in box)
    mw, mh = ix1 - ix0, iy1 - iy0
    polys = _land_polygons(map_source, window, mw, mh) if mw >= 16 and mh >= 16 else []
    if not polys:
        return False
    sea = Image.new("RGBA", (mw, mh), (13, 18, 24, 255))
    sd = ImageDraw.Draw(sea)
    for row in range(mh):
        u = row / max(1, mh - 1)
        sd.line((0, row, mw, row), fill=(round(18 - 6 * u), round(25 - 8 * u), round(33 - 10 * u), 255))
    lon0, lon1, lat0, lat1 = window
    fx, fy = focal_lonlat if focal_lonlat is not None else ((lon0 + lon1) * 0.35, (lat0 + lat1) * 0.65)
    gx, gy, rad = round((fx - lon0) / (lon1 - lon0) * mw), round((lat1 - fy) / (lat1 - lat0) * mh), round(140 * k)
    glow = Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((gx - rad, gy - rad, gx + rad, gy + rad), fill=(196, 154, 70, 44))
    sea.alpha_composite(glow.filter(ImageFilter.GaussianBlur(radius=max(16, round(46 * k)))))
    _hatch_land(sea, polys, mw, mh, k, max(1, round(ctx.theme.rule_weight * k)))
    if a < 1.0:
        sea.putalpha(round(255 * a))
    layer.alpha_composite(sea, dest=(ix0, iy0))
    return True


def _relief_surface(mask_im: Image.Image, polys: list, mw: int, mh: int) -> Image.Image:
    if cv2 is None or np is None or not polys:
        return Image.new("RGBA", (mw, mh), (14, 18, 24, 255))
    land_m = np.asarray(mask_im, dtype=np.uint8)
    dist_s, dist_l = cv2.distanceTransform(255 - land_m, cv2.DIST_L2, 5), cv2.distanceTransform(land_m, cv2.DIST_L2, 5)
    rng = np.random.default_rng(1964)
    n_m = cv2.GaussianBlur(cv2.resize(rng.normal(0.0, 1.0, (mh // 8, mw // 8)).astype(np.float32), (mw, mh), interpolation=cv2.INTER_CUBIC), (31, 31), 10.0)
    n_f = cv2.GaussianBlur(cv2.resize(rng.normal(0.0, 1.0, (mh // 3, mw // 3)).astype(np.float32), (mw, mh), interpolation=cv2.INTER_CUBIC), (11, 11), 3.5)
    elev = cv2.GaussianBlur(np.minimum(dist_l / 90.0, 1.8) * (1.0 + 0.45 * n_m + 0.18 * n_f), (15, 15), 4.0)
    sh = np.clip(0.5 + (-0.7 * cv2.Sobel(elev, cv2.CV_32F, 1, 0, ksize=3) - 0.7 * cv2.Sobel(elev, cv2.CV_32F, 0, 1, ksize=3)) * 1.6, 0.15, 1.15)
    shelf, deep = np.exp(-dist_s / 55.0), np.exp(-dist_s / 260.0)
    c1, c2 = np.exp(-((dist_s - 38.0) ** 2) / 18.0), np.exp(-((dist_s - 105.0) ** 2) / 32.0)
    rgb, il = np.zeros((mh, mw, 3), dtype=np.uint8), land_m > 127
    rgb[:, :, 0] = np.where(il, np.clip(30 + 22 * sh, 22, 68), np.clip(12 + 12 * deep + 22 * shelf + 18 * c1 + 10 * c2, 10, 68)).astype(np.uint8)
    rgb[:, :, 1] = np.where(il, np.clip(33 + 22 * sh, 25, 68), np.clip(16 + 15 * deep + 20 * shelf + 15 * c1 + 9 * c2, 14, 65)).astype(np.uint8)
    rgb[:, :, 2] = np.where(il, np.clip(38 + 20 * sh, 28, 66), np.clip(22 + 18 * deep + 16 * shelf + 10 * c1 + 6 * c2, 18, 65)).astype(np.uint8)
    return Image.fromarray(rgb, "RGB").convert("RGBA")


def _build_3k_relief_chart(window: tuple[float, float, float, float], map_source: MapSource,
                           places: tuple, route: tuple, border_policy: str, ctx: Ctx) -> tuple[Image.Image, int, int, int, int]:
    mw, mh = 3200, 2400
    lon0, lon1, lat0, lat1 = window
    kx, ky = mw / (lon1 - lon0), mh / (lat1 - lat0)
    to_xy = lambda lon, lat: ((lon - lon0) * kx, (lat1 - lat) * ky)
    polys = _land_polygons(map_source, window, mw, mh)
    mask_im = Image.new("L", (mw, mh), 0)
    lmd = ImageDraw.Draw(mask_im)
    for pts in polys:
        lmd.polygon(pts, fill=255)
    master = _relief_surface(mask_im, polys, mw, mh)
    fx, fy = route[0] if route else ((lon0 + lon1) * 0.35, (lat0 + lat1) * 0.65)
    gx, gy = to_xy(fx, fy)
    glow = Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((gx - 380, gy - 380, gx + 380, gy + 380), fill=(196, 154, 70, 48))
    master.alpha_composite(glow.filter(ImageFilter.GaussianBlur(radius=110)))
    _decorate_3k_master(ImageDraw.Draw(master), map_source, window, polys, places, route, border_policy, ctx, mw, mh, to_xy)
    pw, ph, ox, oy = 3360, 6000, 80, 1850
    poster = Image.new("RGB", (pw, ph), ctx.theme.background)
    poster.paste(master.convert("RGB"), (ox, oy))
    pd = ImageDraw.Draw(poster)
    pd.rectangle((ox - 4, oy - 4, ox + mw + 4, oy + mh + 4), outline=(196, 154, 70), width=4)
    pd.rectangle((ox - 16, oy - 16, ox + mw + 16, oy + mh + 16), outline=(120, 96, 48), width=2)
    return poster, mw, mh, ox, oy


def _decorate_3k_master(md: ImageDraw.ImageDraw, map_source: MapSource, window: tuple[float, float, float, float],
                        polys: list, places: tuple, route: tuple, border_policy: str, ctx: Ctx, mw: int, mh: int, to_xy) -> None:
    lon0, lon1, lat0, lat1 = window
    kx, ky = mw / (lon1 - lon0), mh / (lat1 - lat0)
    gf = ctx.fonts.load_role("sans", 24)
    for lon in range(math.ceil(lon0), math.floor(lon1) + 1):
        if lon % 2 == 0:
            lx = round((lon - lon0) * kx)
            md.line((lx, 0, lx, mh), fill=(196, 154, 70, 36 if lon % 4 == 0 else 18), width=2 if lon % 4 == 0 else 1)
            draw_spaced(md, (lx + 10, mh - 46), format_longitude(lon), gf, (175, 160, 130, 150), 0.04)
    for lat in range(math.ceil(lat0), math.floor(lat1) + 1):
        if lat % 2 == 0:
            ly = round((lat1 - lat) * ky)
            md.line((0, ly, mw, ly), fill=(196, 154, 70, 36 if lat % 4 == 0 else 18), width=2 if lat % 4 == 0 else 1)
            draw_spaced(md, (22, ly - 32), format_latitude(lat), gf, (175, 160, 130, 150), 0.04)
    for pts in polys:
        md.line(pts + [pts[0]], fill=(228, 184, 96, 235), width=3)
    if border_policy == "dashed":
        for feat in map_source.features("ne_50m_admin_0_boundary_lines_land.geojson"):
            geom = feat.get("geometry", {})
            raw = geom.get("coordinates", [])
            for line in (raw if geom.get("type") == "MultiLineString" else [raw]):
                pts = [to_xy(c[0], c[1]) for c in line if lon0 - 1 < c[0] < lon1 + 1 and lat0 - 1 < c[1] < lat1 + 1]
                for i in range(0, len(pts) - 1, 2):
                    md.line((pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1]), fill=(165, 156, 140, 95), width=2)
    k3, gap = 2.0, 22
    for p in places:
        px, py = to_xy(p["lon"], p["lat"])
        f = label_font(ctx, p["tier"], k3)
        tw = measure_spaced(p["name"].upper(), f, tier_spec(p["tier"])[1])
        side = p["side"]
        rx = px + gap if side in ("l", "right") else (px - tw / 2 if side in ("above", "below") else px - gap - tw)
        ry = (py - gap - f.size) if side == "above" else ((py + gap) if side == "below" else py - 14)
        draw_place(md, ctx, type("_S", (), {"tidy_ticks": lambda _s: True, "ink": lambda _s, t: t.text, "coastline": lambda _s, t: t.accent})(),
                   p, (rx, ry, rx + tw, ry + f.size), (px, py), 1.0, k3)


def draw_theater_frame(canvas: Canvas, t: float, ctx: Ctx, cache: dict, span: Span, window: tuple[float, float, float, float],
                       zoom_from: tuple[float, float, float, float], map_source: MapSource, places: tuple, route: tuple,
                       route_span: tuple[float, float] | None, border_policy: str, titles: tuple[str, str, str, str],
                       route_label: str = "") -> None:
    """Demo 2 recipe: full-screen 3K hillshade/bathymetry chart zoomed via CvCubicSampler + FX-18 glowing comet beam.

    >>> draw_theater_frame.__name__
    'draw_theater_frame'
    """
    key = ("theater_3k", window, border_policy, len(places), route)
    if key not in cache:
        poster, mw, mh, ox, oy = _build_3k_relief_chart(window, map_source, places, route, border_policy, ctx)
        cache[key] = (Picture(poster, ctx.theme.background), CvCubicSampler(max_cached=8), mw, mh, ox, oy)
    pic, sampler, mw, mh, ox, oy = cache[key]
    lon0, lon1, lat0, lat1 = window
    to_p = lambda lon, lat: (ox + (lon - lon0) / (lon1 - lon0) * mw, oy + (lat1 - lat) / (lat1 - lat0) * mh)
    zx0, zy0 = to_p(zoom_from[0], zoom_from[3])
    zx1, zy1 = to_p(zoom_from[1], zoom_from[2])
    zcx, zcy, zbh = (zx0 + zx1) / 2, (zy0 + zy1) / 2, max(1650, round((zx1 - zx0) * canvas.size[1] / max(1, canvas.size[0])))
    wcx, wcy, wbh = ox + mw / 2, oy + mh / 2 - 40, 5970
    s0, s1 = span[0], span[1]
    dur = max(s1 - s0, 1e-6)
    cam = PlannedCameraFactory(FocusCropPlanner(0.5, canvas.size[1]), SmoothStep()).build(
        [CameraKey(s0, CameraBox(round(zcx), round(zcy), zbh)),
         CameraKey(s0 + 0.22 * dur, CameraBox(round(zcx + 50), round(zcy + 20), round(zbh * 1.08))),
         CameraKey(s0 + 0.66 * dur, CameraBox(round(wcx), round(wcy), wbh)),
         CameraKey(s1, CameraBox(round(wcx), round(wcy), wbh))],
        pic.image.size, canvas.size, curve=True)
    canvas.paste(sampler.sample(pic, cam.crop_at(t), canvas.size), (0, 0))
    rs0, rs1 = route_span if route_span is not None else (s0 + 0.24 * dur, s0 + 0.68 * dur)
    if len(route) >= 2:
        p1, p2 = to_p(*route[0]), to_p(*route[-1])
        ctrl = ((p1[0] + p2[0]) / 2 - 30, (p1[1] + p2[1]) / 2 + 220)
        arc = tuple(((1 - u) ** 2 * p1[0] + 2 * (1 - u) * u * ctrl[0] + u ** 2 * p2[0],
                     (1 - u) ** 2 * p1[1] + 2 * (1 - u) * u * ctrl[1] + u ** 2 * p2[1]) for u in [i / 44 for i in range(45)])
        tracks = [Track(arc, start=rs0, until=rs1, kind="trail", colour=(214, 172, 88), width=4.0, head=6.5),
                  Track(arc, start=rs0, until=rs1, kind="shot", colour=(255, 232, 168), width=7.0, head=10.0, tail=0.30, linger=2.2)]
        TrackAnimation(cam, tracks, span, edge=0.2).draw(canvas, t, ctx)
    _draw_theater_hud(canvas, t, ctx, cam, route, rs0, rs1, to_p, titles, route_label)


def _draw_theater_hud(canvas: Canvas, t: float, ctx: Ctx, cam, route: tuple, rs0: float, rs1: float,
                      to_p, titles: tuple[str, str, str, str], route_label: str) -> None:
    w, h = canvas.size
    k = w / ctx.theme.reference_width
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    fig, title, sub, footer = titles
    hx, hy = round(w * 0.07), round(h * 0.11)
    if fig:
        draw_spaced(od, (hx, hy), fig.upper(), ctx.fonts.load_role("sans_bold", max(14, round(19 * k))), (196, 154, 70, 245), 0.14)
        hy += round(28 * k)
    if title:
        tf = ctx.fonts.load_role("serif_semibold", max(26, round(38 * k)))
        od.text((hx, hy), title, font=tf, fill=(242, 240, 234, 250), anchor="lt")
        hy += round(tf.size * 1.3)
    if sub:
        od.text((hx, hy), sub, font=ctx.fonts.load_role("serif", max(15, round(20 * k))), fill=(196, 154, 70, 230), anchor="lt")
    if route_label and len(route) >= 2 and t >= rs0 + 0.35 * (rs1 - rs0):
        p1, p2 = to_p(*route[0]), to_p(*route[-1])
        ctrl = ((p1[0] + p2[0]) / 2 - 30, (p1[1] + p2[1]) / 2 + 220)
        u = 0.52
        mp = ((1 - u) ** 2 * p1[0] + 2 * (1 - u) * u * ctrl[0] + u ** 2 * p2[0],
              (1 - u) ** 2 * p1[1] + 2 * (1 - u) * u * ctrl[1] + u ** 2 * p2[1])
        sx, sy = cam.transform_at(t).apply_point(*mp)
        la = min(1.0, (t - (rs0 + 0.35 * (rs1 - rs0))) / max(0.25 * (rs1 - rs0), 0.1))
        st = type("_S", (), {"tidy_ticks": lambda _s: True, "coastline": lambda _s, th: th.accent, "route": lambda _s, th: th.accent})()
        draw_route_label(od, ctx, st, route_label, (sx - 10, sy), (sx + 10, sy), la, k)
    if footer:
        ff = ctx.fonts.load_role("sans_bold", max(12, round(15 * k)))
        fw = measure_spaced(footer.upper(), ff, 0.14)
        draw_spaced(od, (round(w * 0.93) - fw, round(h * 0.90)), footer.upper(), ff, (196, 154, 70, 215), 0.14)
    canvas.composite(ov)


def draw_animated_curved_route(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, text: str, p1: tuple[float, float], p2: tuple[float, float],
                               a: float, k: float, rw: int, progress: float = 1.0) -> None:
    """Curved schematic radio arc with origin radar rings, arrowhead and legend pill for static/plate mode.

    >>> draw_animated_curved_route.__name__
    'draw_animated_curved_route'
    """
    route_c = (238, 198, 112, round(245 * a))
    ctrl = ((p1[0] + p2[0]) / 2 - 14 * k, (p1[1] + p2[1]) / 2 + 56 * k)
    bez = lambda u: ((1 - u) ** 2 * p1[0] + 2 * (1 - u) * u * ctrl[0] + u ** 2 * p2[0],
                     (1 - u) ** 2 * p1[1] + 2 * (1 - u) * u * ctrl[1] + u ** 2 * p2[1])
    for rr, alp in ((round(16 * k), 115), (round(9 * k), 190)):
        d.ellipse((p1[0] - rr, p1[1] - rr, p1[0] + rr, p1[1] + rr), outline=(242, 202, 118, round(alp * a)), width=max(1, round(1.5 * k)))
    d.ellipse((p1[0] - 4, p1[1] - 4, p1[0] + 4, p1[1] + 4), fill=(248, 214, 132, round(255 * a)))
    steps = 44
    for s_i in range(0, steps - 2, 2):
        q1, q2 = bez(s_i / steps), bez((s_i + 1.15) / steps)
        d.line((q1[0], q1[1], q2[0], q2[1]), fill=route_c, width=max(2, rw))
    qt, qp = bez(0.97), bez(0.91)
    ang, al = math.atan2(qt[1] - qp[1], qt[0] - qp[0]), max(9, round(11 * k))
    d.polygon([qt, (qt[0] - al * math.cos(ang - 0.45), qt[1] - al * math.sin(ang - 0.45)),
               (qt[0] - al * math.cos(ang + 0.45), qt[1] - al * math.sin(ang + 0.45))], fill=(248, 214, 132, round(255 * a)))
    mid = bez(0.52)
    draw_route_label(d, ctx, style, text, (mid[0] - 10, mid[1]), (mid[0] + 10, mid[1]), a, k)
