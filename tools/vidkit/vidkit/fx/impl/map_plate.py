"""FX-08 museum map plate with Natural Earth vectors, coordinate graticule and neatline (VK-72, PRO-003, D-022, D-108)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, MapSource, Rect, Span, VidkitError
from vidkit.scene import Layer, LayerKind

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, fade, measure_spaced, wrap_text
from .ink_cache import cached_layer
from .map_styles import PaperMapStyle

__all__ = ["MapPlate"]

NO_GO = (
    ("Hoàng Sa (Paracel)", 110.9, 113.0, 15.6, 17.2),
    ("Trường Sa (Spratly)", 111.0, 118.0, 6.0, 12.2),
)


def _norm_place(p: dict | tuple) -> dict:
    if isinstance(p, tuple):
        name = p[0]
        lon = p[1] if len(p) > 1 else 0.0
        lat = p[2] if len(p) > 2 else 0.0
        side = p[3] if len(p) > 3 else "l"
        return {"name": str(name), "lon": float(lon), "lat": float(lat), "side": str(side)}
    return {
        "name": str(p.get("name", "")),
        "lon": float(p.get("lon", 0.0)),
        "lat": float(p.get("lat", 0.0)),
        "side": str(p.get("side", "l")),
    }


def _validate_window_and_policy(window: tuple[float, float, float, float], border_policy: str) -> None:
    lon0, lon1, lat0, lat1 = window
    if lon1 <= lon0 or lat1 <= lat0:
        raise VidkitError(f"invalid map window {window}", fix="provide window as (lon0, lon1, lat0, lat1) with lon1 > lon0 and lat1 > lat0")
    for name, a, b, c, d in NO_GO:
        if lon0 < b and lon1 > a and lat0 < d and lat1 > c:
            raise VidkitError(f"map window ({window}) reaches {name} (D-022)", fix="adjust window coordinates or zoom level")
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

    def __init__(self,
                 span: Span | tuple[float, float],
                 window: tuple[float, float, float, float],
                 map_source: MapSource | None = None,
                 places: Sequence[dict | tuple] = (),
                 route: Sequence[dict | tuple] = (),
                 rivers: Sequence[str] = (),
                 border_policy: str = "none",
                 fig: str = "FIG. 1",
                 title: str = "",
                 subtitle: str = "",
                 footer: str = "",
                 source: str = "Natural Earth",
                 map_box: tuple[float, float, float, float] | None = None,
                 edge: float = 0.4,
                 graticule: bool = True,
                 scale_bar: bool = True,
                 style: MapStyle | None = None) -> None:
        _validate_window_and_policy(window, border_policy)
        self._span = Span.from_value(span)
        self._window = window
        self._map_source = map_source
        self._places = tuple(_norm_place(p) for p in places)
        self._route = tuple((float(p[0]), float(p[1])) if isinstance(p, (tuple, list)) else (float(p["lon"]), float(p["lat"])) for p in route)
        self._rivers = tuple(str(r) for r in rivers)
        self._border_policy = border_policy
        self._fig = fig.strip()
        self._title = title.strip()
        self._subtitle = subtitle.strip()
        self._footer = footer.strip()
        self._source = source.strip()
        self._map_box = map_box
        self._edge = edge
        self._graticule = graticule
        self._scale_bar = scale_bar
        self._style = style if style is not None else PaperMapStyle()
        self._cache: OrderedDict = OrderedDict()

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def text(self) -> str:
        parts = [self._fig, self._title, self._subtitle]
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
        return (round(w * 0.08), round(h * 0.28), round(w * 0.92), round(h * 0.86))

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
        font = ctx.fonts.load_role("serif_semibold", max(14, round(18 * k)))
        to_xy, gap, rects = self._to_xy(size), max(8, round(12 * k)), []
        for p in self._places:
            px, py = to_xy(p["lon"], p["lat"])
            text = p["name"].upper()
            tw = measure_spaced(text, font, 0.12)
            x = px + gap if p["side"] in ("l", "left") else px - gap - tw
            y = py - max(6, round(8 * k))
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
                    d.polygon(pts, fill=land_fill, outline=coast_col, width=rw)

    def _draw_borders(self, d: ImageDraw.ImageDraw, ctx: Ctx, to_xy, a: float, k: float) -> None:
        if self._border_policy != "dashed" or self._map_source is None:
            return
        lon0, lon1, lat0, lat1 = self._window
        rw = max(1, round(ctx.theme.rule_weight * k))
        b_col = self._style.ink(ctx.theme) + (round(220 * a),)
        for feat in self._map_source.features("ne_50m_admin_0_boundary_lines_land.geojson"):
            geom = feat.get("geometry", {})
            coords = geom.get("coordinates", [])
            lines = coords if geom.get("type") == "MultiLineString" else [coords]
            for line in lines:
                pts = [to_xy(c[0], c[1]) for c in line if lon0 - 1 < c[0] < lon1 + 1 and lat0 - 1 < c[1] < lat1 + 1]
                if len(pts) > 1:
                    for i in range(len(pts) - 1):
                        p1, p2 = pts[i], pts[i + 1]
                        d.line((p1[0], p1[1], p2[0], p2[1]), fill=b_col, width=rw)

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
                draw_spaced(d, (gx - max(12, round(16 * k)), y1 + max(6, round(8 * k))), f"{lon}°E", sans_f, rule_c, 0.0)
        lat_step = 3 if (lat1 - lat0) > 10 else 1
        for lat in range(math.ceil(lat0), math.floor(lat1) + 1):
            if lat % lat_step == 0:
                gy = y0 + (lat1 - lat) * ky
                d.line((x0 - max(4, round(6 * k)), gy, x0, gy), fill=rule_c, width=1)
                draw_spaced(d, (x0 - max(36, round(46 * k)), gy - max(6, round(8 * k))), f"{lat}°N", sans_f, rule_c, 0.0)

    def _draw_scale_bar(self, d: ImageDraw.ImageDraw, ctx: Ctx, box: tuple[float, float, float, float], a: float, k: float) -> None:
        if not self._scale_bar:
            return
        x0, y0, x1, y1 = box
        lon0, lon1, lat0, lat1 = self._window
        kx = (x1 - x0) / (lon1 - lon0)
        mid_lat = (lat0 + lat1) / 2
        km_px = kx / (111.32 * math.cos(math.radians(mid_lat)))
        sx, sy = x0 + max(20, round(30 * k)), y1 - max(30, round(42 * k))
        seg_km = 100 if (lon1 - lon0) > 15 else 50
        for i in range(4):
            x_a, x_b = sx + i * seg_km * km_px, sx + (i + 1) * seg_km * km_px
            fill = self._style.ink(ctx.theme) + (round(255 * a),) if i % 2 == 0 else self._style.sea_fill(ctx.theme) + (round(255 * a),)
            d.rectangle((x_a, sy, x_b, sy + max(6, round(8 * k))), fill=fill, outline=self._style.ink(ctx.theme) + (round(255 * a),), width=1)
        sans_f = ctx.fonts.load_role("sans", max(11, round(14 * k)))
        ink_c = self._style.ink(ctx.theme) + (round(255 * a),)
        draw_spaced(d, (sx - 4, sy + max(8, round(12 * k))), f"0", sans_f, ink_c, 0.0)
        draw_spaced(d, (sx + 2 * seg_km * km_px - 8, sy + max(8, round(12 * k))), f"{2 * seg_km}", sans_f, ink_c, 0.0)
        draw_spaced(d, (sx + 4 * seg_km * km_px - 14, sy + max(8, round(12 * k))), f"{4 * seg_km} km", sans_f, ink_c, 0.0)

    def _draw_route_and_places(self, d: ImageDraw.ImageDraw, ctx: Ctx, size: tuple[int, int], a: float, k: float) -> None:
        to_xy = self._to_xy(size)
        rw = max(1, round(ctx.theme.rule_weight * k))
        ink_c = self._style.ink(ctx.theme) + (round(255 * a),)
        route_c = self._style.route(ctx.theme) + (round(255 * a),)
        if len(self._route) > 1:
            for i in range(len(self._route) - 1):
                p1, p2 = to_xy(*self._route[i]), to_xy(*self._route[i + 1])
                dist = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
                n = max(round(dist // max(8, round(12 * k))), 1)
                for step in range(0, n, 2):
                    u1, u2 = step / n, (step + 1) / n
                    d.line((p1[0] + (p2[0] - p1[0]) * u1, p1[1] + (p2[1] - p1[1]) * u1,
                            p1[0] + (p2[0] - p1[0]) * u2, p1[1] + (p2[1] - p1[1]) * u2), fill=route_c, width=max(2, rw + 1))
        place_f = ctx.fonts.load_role("serif_semibold", max(14, round(18 * k)))
        for p, rect in zip(self._places, self.label_rects(size, ctx)):
            px, py = to_xy(p["lon"], p["lat"])
            r = max(4, round(6 * k))
            d.ellipse((px - r, py - r, px + r, py + r), fill=ctx.theme.accent + (round(255 * a),), outline=ink_c, width=rw)
            draw_spaced(d, (rect[0], rect[1]), p["name"].upper(), place_f, ink_c, 0.12)

    @property
    def static_spans(self) -> tuple[Span, ...]:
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
        coast = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        cd = ImageDraw.Draw(coast)
        self._draw_land(cd, ctx, to_xy, a, k)
        self._draw_borders(cd, ctx, to_xy, a, k)
        inner = (math.ceil(box[0]) + rw, math.ceil(box[1]) + rw, math.floor(box[2]) - rw + 1, math.floor(box[3]) - rw + 1)
        if inner[2] > inner[0] and inner[3] > inner[1]:
            layer.alpha_composite(coast.crop(inner), dest=inner[:2])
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
