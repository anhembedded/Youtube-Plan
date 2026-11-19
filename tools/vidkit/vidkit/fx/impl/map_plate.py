"""FX-08 museum map plate with Natural Earth vectors, coordinate graticule and neatline (VK-72, PRO-003, D-022, D-108, D-147)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence
import copy
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, MapSource, Rect, Span, VidkitError
from vidkit.scene import Layer, LayerKind

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, fade, measure_spaced, wrap_text
from .ink_cache import cached_layer
from .map_marks import TIER_NAMES, draw_place, format_latitude, format_longitude, draw_route_label, label_font, paint_sea, tidy_lat_label, tier_spec
from .map_relief import draw_animated_curved_route, draw_theater_frame, paint_clean_dark_chart
from .map_styles import PaperMapStyle

__all__ = ["MapPlate"]

def _norm_place(p: dict | tuple) -> dict:
    if isinstance(p, tuple):
        name = p[0]
        lon = p[1] if len(p) > 1 else 0.0
        lat = p[2] if len(p) > 2 else 0.0
        side = p[3] if len(p) > 3 else "l"
        return {"name": str(name), "lon": float(lon), "lat": float(lat), "side": str(side), "tier": "major"}
    tier = str(p.get("tier", "major"))
    if tier not in TIER_NAMES:
        raise VidkitError(f"invalid place tier {tier!r}", fix="use 'major', 'minor' or 'sea'")
    return {
        "name": str(p.get("name", "")),
        "lon": float(p.get("lon", 0.0)),
        "lat": float(p.get("lat", 0.0)),
        "side": str(p.get("side", "l")),
        "tier": tier,
    }


def _validate_window_and_policy(window: tuple[float, float, float, float], border_policy: str) -> None:
    lon0, lon1, lat0, lat1 = window
    if lon1 <= lon0 or lat1 <= lat0:
        raise VidkitError(f"invalid map window {window}", fix="provide window as (lon0, lon1, lat0, lat1) with lon1 > lon0 and lat1 > lat0")
    if not (-89.0 <= lat0 and lat1 <= 89.0):
        raise VidkitError(f"map window {window} reaches the poles", fix="keep both latitudes between -89 and 89 degrees")
    if border_policy not in ("none", "dashed"):
        raise VidkitError(f"invalid border_policy {border_policy!r}", fix="use 'none' or 'dashed'")


class MapPlate(Layer):
    """Museum map plate with vector coastlines, graticule ticks, neatline and route annotations.

    >>> MapPlate((0.0, 4.0), (103.0, 128.0, 27.0, 42.0), title="Tuyến tuần").kind.value
    'image'
    """
    kind = LayerKind.IMAGE

    def __init__(self, span: Span | tuple[float, float], window: tuple[float, float, float, float], map_source: MapSource | None = None,
                 places: Sequence[dict | tuple] = (), route: Sequence[dict | tuple] = (), rivers: Sequence[str] = (), border_policy: str = "none",
                 fig: str = "FIG. 1", title: str = "", subtitle: str = "", footer: str = "", source: str = "Natural Earth",
                 map_box: tuple[float, float, float, float] | None = None, edge: float = 0.4, graticule: bool = True, scale_bar: bool = True,
                 route_label: str = "", push: float = 0.0, zoom_from: tuple[float, float, float, float] | None = None,
                 route_span: tuple[float, float] | None = None, relief: bool = True, style: MapStyle | None = None) -> None:
        _validate_window_and_policy(window, border_policy)
        if zoom_from is not None:
            _validate_window_and_policy(zoom_from, border_policy)
        self._span, self._window, self._map_source = Span.from_value(span), window, map_source
        self._places = tuple(_norm_place(p) for p in places)
        self._route = tuple((float(p[0]), float(p[1])) if isinstance(p, (tuple, list)) else (float(p["lon"]), float(p["lat"])) for p in route)
        self._rivers, self._border_policy = tuple(str(r) for r in rivers), border_policy
        self._fig, self._title, self._subtitle = fig.strip(), title.strip(), subtitle.strip()
        self._footer, self._source, self._route_label = footer.strip(), source.strip(), route_label.strip()
        self._map_box, self._edge, self._graticule, self._scale_bar = map_box, edge, graticule, scale_bar
        self._push, self._style = max(0.0, float(push)), (style if style is not None else PaperMapStyle())
        self._zoom_from, self._route_span, self._relief, self._route_prog = zoom_from, route_span, bool(relief), 1.0
        self._cache: OrderedDict = OrderedDict()

    @property
    def span(self) -> Span:
        return self._span

    @property
    def moving(self) -> bool:
        return self._push > 0 or self._zoom_from is not None or self._route_span is not None

    @property
    def source(self) -> str:
        return self._source

    @property
    def text(self) -> str:
        parts = [self._fig, self._title, self._subtitle, self._route_label]
        parts.extend(p["name"] for p in self._places)
        return " ".join(p for p in parts if p)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        w, h = size
        return Rect(round(w * 0.05), round(h * 0.12), round(w * 0.95), round(h * 0.92))

    def _box_coords(self, w: int, h: int) -> tuple[float, float, float, float]:
        if self._map_box is not None:
            bx0, by0, bx1, by1 = self._map_box
            return (bx0 * w if bx0 < 1.0 else bx0, by0 * h if by0 < 1.0 else by0,
                    bx1 * w if bx1 < 1.0 else bx1, by1 * h if by1 < 1.0 else by1)
        if w > h:
            return (round(w * 0.08), round(h * 0.18), round(w * 0.68), round(h * 0.88))
        left_k = 0.115 if self._style.tidy_ticks() else 0.08
        return (round(w * left_k), round(h * 0.28), round(w * 0.92), round(h * 0.86))

    def fitted_box(self, size: tuple[int, int]) -> tuple[float, float, float, float]:
        """The box the map is drawn in: the allotted box shrunk to the true shape of the window (a degree of longitude is `cos(latitude)` of a degree of
        latitude) and centred, so the map is never stretched.

        >>> MapPlate((0.0, 4.0), (103.0, 128.0, 27.0, 42.0)).fitted_box((1920, 1080))[0] > 0
        True
        """
        bx0, by0, bx1, by1 = self._box_coords(*size)
        lon0, lon1, lat0, lat1 = self._window
        ratio = (lon1 - lon0) * math.cos(math.radians((lat0 + lat1) / 2)) / (lat1 - lat0)
        bw, bh = bx1 - bx0, by1 - by0
        nw, nh = (bh * ratio, bh) if bw / bh > ratio else (bw, bw / ratio)
        cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
        return (cx - nw / 2, cy - nh / 2, cx + nw / 2, cy + nh / 2)

    def _to_xy(self, size: tuple[int, int]):
        x0, y0, x1, y1 = self.fitted_box(size)
        lon0, lon1, lat0, lat1 = self._window
        kx, ky = (x1 - x0) / (lon1 - lon0), (y1 - y0) / (lat1 - lat0)
        return lambda lon, lat: (x0 + (lon - lon0) * kx, y0 + (lat1 - lat) * ky)

    def label_rects(self, size: tuple[int, int], ctx: Ctx) -> list[tuple[float, float, float, float]]:
        """The boxes of the place names as they are drawn, moved down where two would lie on one another, in the order of `places`.

        >>> MapPlate((0.0, 4.0), (103.0, 128.0, 27.0, 42.0)).label_rects((1920, 1080), None)
        []
        """
        if not self._places:
            return []
        k = size[0] / ctx.theme.reference_width
        to_xy, gap, rects = self._to_xy(size), max(8, round(12 * k)), []
        for p in self._places:
            font = label_font(ctx, p["tier"], k)
            px, py = to_xy(p["lon"], p["lat"])
            tw = measure_spaced(p["name"].upper(), font, tier_spec(p["tier"])[1])
            side = p["side"]
            if self._style.tidy_ticks() and side in ("above", "below", "right"):
                if side == "right":
                    x, y = px + gap, py - max(6, round(8 * k))
                elif side == "above":
                    x, y = px - tw / 2, py - gap - font.size
                else:
                    x, y = px - tw / 2, py + gap
            else:
                x = px + gap if side in ("l", "left") else px - gap - tw
                y = py - max(6, round(8 * k))
            if p["tier"] == "sea":
                x, y = px - tw / 2, py - font.size / 2
            for _ in range(8):
                if not any(x < r[2] and r[0] < x + tw and y < r[3] and r[1] < y + font.size for r in rects):
                    break
                y += font.size + 2
            rects.append((x, y, x + tw, y + font.size))
        return rects

    def _draw_land(self, d: ImageDraw.ImageDraw, ctx: Ctx, to_xy, a: float, k: float) -> None:
        if self._map_source is None:
            return
        lon0, lon1, lat0, lat1 = self._window
        land_fill = self._style.land_fill(ctx.theme) + (round(255 * a),)
        coast_col = self._style.coastline(ctx.theme) + (round(220 * a),)
        rw = max(1, round(ctx.theme.rule_weight * k))
        dark = self._style.tidy_ticks()
        for feat in self._map_source.features("ne_50m_land.geojson"):
            geom = feat.get("geometry", {})
            coords = geom.get("coordinates", [])
            polys = coords if geom.get("type") == "MultiPolygon" else [coords]
            for poly in polys:
                ring = poly[0] if poly else []
                if not ring:
                    continue
                if max(c[0] for c in ring) < lon0 - 1 or min(c[0] for c in ring) > lon1 + 1 or max(c[1] for c in ring) < lat0 - 1 or min(c[1] for c in ring) > lat1 + 1:
                    continue
                pts = [to_xy(c[0], c[1]) for c in ring]
                if len(pts) > 2:
                    if dark:
                        d.line(pts + [pts[0]], fill=self._style.coastline(ctx.theme) + (round(38 * a),), width=rw + 5)
                        d.line(pts + [pts[0]], fill=self._style.coastline(ctx.theme) + (round(75 * a),), width=rw + 2)
                    d.polygon(pts, fill=land_fill, outline=coast_col, width=rw)

    def _draw_borders(self, d: ImageDraw.ImageDraw, ctx: Ctx, to_xy, a: float, k: float) -> None:
        if self._border_policy != "dashed" or self._map_source is None:
            return
        lon0, lon1, lat0, lat1 = self._window
        rw = max(1, round(ctx.theme.rule_weight * k))
        dark = self._style.tidy_ticks()
        b_col = (155, 148, 136, round(90 * a)) if dark else self._style.ink(ctx.theme) + (round(220 * a),)
        for feat in self._map_source.features("ne_50m_admin_0_boundary_lines_land.geojson"):
            geom = feat.get("geometry", {})
            coords = geom.get("coordinates", [])
            lines = coords if geom.get("type") == "MultiLineString" else [coords]
            for line in lines:
                pts = [to_xy(c[0], c[1]) for c in line if lon0 - 1 < c[0] < lon1 + 1 and lat0 - 1 < c[1] < lat1 + 1]
                if len(pts) > 1:
                    for i in range(len(pts) - 1):
                        if dark and i % 2 == 1:
                            continue
                        p1, p2 = pts[i], pts[i + 1]
                        d.line((p1[0], p1[1], p2[0], p2[1]), fill=b_col, width=1 if dark else rw)

    def _draw_graticules(self, d: ImageDraw.ImageDraw, ctx: Ctx, box: tuple[float, float, float, float], a: float, k: float) -> None:
        x0, y0, x1, y1 = box
        lon0, lon1, lat0, lat1 = self._window
        kx, ky = (x1 - x0) / (lon1 - lon0), (y1 - y0) / (lat1 - lat0)
        sans_f = ctx.fonts.load_role("sans", max(12, round(16 * k)))
        rule_c = self._style.coastline(ctx.theme) + (round(255 * a),)
        ink_c = self._style.ink(ctx.theme) + (round(255 * a),)
        lon_step = 4 if (lon1 - lon0) > 15 else 2
        for lon in range(math.ceil(lon0), math.floor(lon1) + 1):
            if lon % lon_step == 0:
                gx = x0 + (lon - lon0) * kx
                d.line((gx, y1, gx, y1 + max(4, round(6 * k))), fill=rule_c, width=1)
                draw_spaced(d, (gx - max(12, round(16 * k)), y1 + max(6, round(8 * k))), format_longitude(lon), sans_f, rule_c, 0.0)
        lat_step = 3 if (lat1 - lat0) > 10 else 1
        for lat in range(math.ceil(lat0), math.floor(lat1) + 1):
            if lat % lat_step == 0:
                gy = y0 + (lat1 - lat) * ky
                d.line((x0 - max(4, round(6 * k)), gy, x0, gy), fill=rule_c, width=1)
                if self._style.tidy_ticks():
                    tidy_lat_label(d, ctx, x0, gy, format_latitude(lat), rule_c, k)
                else:
                    draw_spaced(d, (x0 - max(36, round(46 * k)), gy - max(6, round(8 * k))), format_latitude(lat), sans_f, rule_c, 0.0)

    def _draw_scale_bar(self, d: ImageDraw.ImageDraw, ctx: Ctx, box: tuple[float, float, float, float], a: float, k: float) -> None:
        if not self._scale_bar:
            return
        x0, y0, x1, y1 = box
        lon0, lon1, lat0, lat1 = self._window
        kx = (x1 - x0) / (lon1 - lon0)
        mid_lat = (lat0 + lat1) / 2
        km_px = kx / (111.32 * math.cos(math.radians(mid_lat)))
        seg_km = 100 if (lon1 - lon0) > 15 else 50
        dark = self._style.tidy_ticks()
        if dark and (lon1 - lon0) > 15:
            sx = x0 + (x1 - x0 - 4 * seg_km * km_px) * 0.56
        else:
            sx = x0 + max(20, round(30 * k))
        sy = y1 - max(30, round(42 * k))
        bar_c = (self._style.coastline(ctx.theme) if dark else self._style.ink(ctx.theme)) + (round(225 * a),)
        for i in range(4):
            x_a, x_b = sx + i * seg_km * km_px, sx + (i + 1) * seg_km * km_px
            fill = bar_c if i % 2 == 0 else self._style.sea_fill(ctx.theme) + (round(240 * a),)
            d.rectangle((x_a, sy, x_b, sy + max(6, round(8 * k))), fill=fill, outline=bar_c, width=1)
        sans_f = ctx.fonts.load_role("sans", max(11, round(14 * k)))
        ink_c = bar_c if dark else self._style.ink(ctx.theme) + (round(255 * a),)
        draw_spaced(d, (sx - 4, sy + max(8, round(12 * k))), f"0", sans_f, ink_c, 0.0)
        draw_spaced(d, (sx + 2 * seg_km * km_px - 8, sy + max(8, round(12 * k))), f"{2 * seg_km}", sans_f, ink_c, 0.0)
        draw_spaced(d, (sx + 4 * seg_km * km_px - 14, sy + max(8, round(12 * k))), f"{4 * seg_km} km", sans_f, ink_c, 0.0)

    def _draw_route_and_places(self, d: ImageDraw.ImageDraw, ctx: Ctx, size: tuple[int, int], a: float, k: float) -> None:
        to_xy = self._to_xy(size)
        rw = max(1, round(ctx.theme.rule_weight * k))
        route_c = self._style.route(ctx.theme) + (round(255 * a),)
        if len(self._route) > 1:
            if self._style.tidy_ticks() and len(self._route) == 2:
                draw_animated_curved_route(d, ctx, self._style, self._route_label, to_xy(*self._route[0]), to_xy(*self._route[1]),
                                           a, k, rw, progress=self._route_prog)
            else:
                for i in range(len(self._route) - 1):
                    p1, p2 = to_xy(*self._route[i]), to_xy(*self._route[i + 1])
                    dist = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
                    n = max(round(dist // max(8, round(12 * k))), 1)
                    for step in range(0, n, 2):
                        u1, u2 = step / n, (step + 1) / n
                        d.line((p1[0] + (p2[0] - p1[0]) * u1, p1[1] + (p2[1] - p1[1]) * u1,
                                p1[0] + (p2[0] - p1[0]) * u2, p1[1] + (p2[1] - p1[1]) * u2), fill=route_c, width=max(2, rw + 1))
                draw_route_label(d, ctx, self._style, self._route_label, to_xy(*self._route[0]), to_xy(*self._route[-1]), a, k)
        lon0, lon1, lat0, lat1 = self._window
        for p, rect in zip(self._places, self.label_rects(size, ctx)):
            if self._zoom_from is not None and not (lon0 <= p["lon"] <= lon1 and lat0 <= p["lat"] <= lat1):
                continue
            draw_place(d, ctx, self._style, p, rect, to_xy(p["lon"], p["lat"]), a, k)

    def _pushed(self, t: float) -> "MapPlate":
        """A copy whose window has closed in on its centre by `push` at `t`.

        >>> MapPlate((0.0, 4.0), (100.0, 110.0, 10.0, 20.0), push=1.0)._pushed(4.0)._window
        (102.5, 107.5, 12.5, 17.5)
        """
        u = min(1.0, max(0.0, (t - self._span[0]) / max(self._span[1] - self._span[0], 1e-6)))
        f = 1.0 / (1.0 + self._push * u)
        lon0, lon1, lat0, lat1 = self._window
        cx, cy, hw, hh = (lon0 + lon1) / 2, (lat0 + lat1) / 2, (lon1 - lon0) / 2 * f, (lat1 - lat0) / 2 * f
        clone = copy.copy(self)
        clone._window = (cx - hw, cx + hw, cy - hh, cy + hh)
        clone._cache = OrderedDict()
        return clone

    @property
    def static_spans(self) -> tuple[Span, ...]:
        if self.moving:
            return ()
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def clear_cache(self) -> None:
        self._cache.clear()

    def _paint_layer(self, size: tuple[int, int], ctx: Ctx, a: float) -> Image.Image:
        w, h = size
        k = w / ctx.theme.reference_width
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        plate_box = (round(w * 0.05), round(h * 0.12), round(w * 0.95), round(h * 0.92))
        rw = max(1, round(ctx.theme.rule_weight * k))
        d.rounded_rectangle(plate_box, radius=round(ctx.theme.corner_radius * k),
                            fill=self._style.plate_fill(ctx.theme) + (round(255 * a * ctx.theme.panel_opacity),),
                            outline=self._style.coastline(ctx.theme) + (round(220 * a),), width=rw)
        box = self.fitted_box((w, h))
        to_xy = self._to_xy((w, h))
        ink = self._style.ink(ctx.theme) + (round(255 * a),)
        d.rectangle(box, fill=self._style.sea_fill(ctx.theme) + (round(255 * a),), outline=ink, width=rw)
        focal = self._route[0] if self._route else None
        has_clean = self._relief and paint_clean_dark_chart(layer, box, self._window, self._map_source, self._style, ctx, a, k, focal)
        paint_sea(layer, box, self._window, self._style, ctx, a, k, grid_only=has_clean)
        coast = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        cd = ImageDraw.Draw(coast)
        if not has_clean:
            self._draw_land(cd, ctx, to_xy, a, k)
        self._draw_borders(cd, ctx, to_xy, a, k)
        inner = (math.ceil(box[0]) + rw, math.ceil(box[1]) + rw, math.floor(box[2]) - rw + 1, math.floor(box[3]) - rw + 1)
        if inner[2] > inner[0] and inner[3] > inner[1]:
            layer.alpha_composite(coast.crop(inner), dest=inner[:2])
        if self._style.tidy_ticks():
            d.rectangle(box, outline=self._style.coastline(ctx.theme) + (round(195 * a),), width=rw)
            d.rectangle((box[0] + 5, box[1] + 5, box[2] - 5, box[3] - 5), outline=self._style.coastline(ctx.theme) + (round(60 * a),), width=1)
        if self._graticule:
            self._draw_graticules(d, ctx, box, a, k)
        self._draw_scale_bar(d, ctx, box, a, k)
        self._draw_route_and_places(d, ctx, (w, h), a, k)
        self._draw_labels(d, ctx, w, h, self._box_coords(w, h)[2], a, k)
        return layer

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        if self._zoom_from is not None and self._style.tidy_ticks() and self._map_source is not None:
            titles = (self._fig, self._title, self._subtitle, self._footer)
            draw_theater_frame(canvas, t, ctx, self._cache, self._span, self._window, self._zoom_from,
                               self._map_source, self._places, self._route, self._route_span, self._border_policy, titles, self._route_label)
            return
        if self.moving:
            canvas.composite(self._pushed(t)._paint_layer(canvas.size, ctx, a))
            return
        if a >= 1.0:
            patch = cached_layer(self._cache, canvas.size, (ctx.theme, ctx.fonts, ctx.text, self._map_source, type(self._style)),
                                 lambda: self._paint_layer(canvas.size, ctx, 1.0), limit=2)
            canvas.composite(patch)
            return
        canvas.composite(self._paint_layer(canvas.size, ctx, a))

    def _draw_labels(self, d: ImageDraw.ImageDraw, ctx: Ctx, w: int, h: int, x1: float, a: float, k: float) -> None:
        pad = max(20, round(30 * k))
        head_x = round(x1 + pad) if w > h else round(w * 0.08)
        head_y = round(h * 0.18) if w > h else round(h * 0.15)
        room = max(round(w * 0.95) - pad - head_x, 1)
        if self._fig:
            fig_f = ctx.fonts.load_role("sans_bold", max(16, round(20 * k)))
            draw_spaced(d, (head_x, head_y), self._fig.upper(), fig_f, self._style.eyebrow(ctx.theme) + (round(255 * a),), ctx.theme.caps_tracking)
            head_y += max(20, round(26 * k))
        if self._title:
            min_f = 40 if h > w else 28
            title_f = ctx.fonts.load_role("serif_semibold", max(min_f, round(36 * k)))
            for line in wrap_text(self._title, title_f, room):
                d.text((head_x, head_y), line, font=title_f, fill=self._style.ink(ctx.theme) + (round(255 * a),), anchor="lt")
                head_y += round(title_f.size * 1.35)
        if self._subtitle:
            sub_f = ctx.fonts.load_role("serif", max(16, round(20 * k)))
            for line in wrap_text(self._subtitle, sub_f, room):
                d.text((head_x, head_y), line, font=sub_f, fill=self._style.coastline(ctx.theme) + (round(255 * a),), anchor="lt")
                head_y += round(sub_f.size * 1.35)
        if self._footer:
            foot_f = ctx.fonts.load_role("sans_bold", max(12, round(16 * k)))
            draw_spaced(d, (round(w * 0.94) - measure_spaced(self._footer.upper(), foot_f, 0.15), round(h * 0.89)),
                        self._footer.upper(), foot_f, self._style.coastline(ctx.theme) + (round(255 * a),), 0.15)
