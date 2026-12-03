"""FX-08 museum map plate with Natural Earth vectors, coordinate graticule and neatline (VK-72, PRO-003, D-022, D-108, D-147)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence
import copy
import math

from PIL import Image, ImageDraw
from vidkit.core import Canvas, Ctx, MapSource, Rect, Span, VidkitError
from vidkit.scene import Layer, LayerKind, SceneError
from ..contracts.map_style import MapStyle
from .drawing import fade, measure_spaced
from .map_axes import draw_graticules, draw_scale_bar, km_per_pixel_x
from .map_glass import finish_glass
from .map_heading import draw_heading, heading_rects, places_rects
from .ink_cache import cached_layer
from .map_marks import TIER_NAMES, draw_borders, draw_place, draw_route_label, label_font, paint_grid, paint_sea, tier_spec
from .map_regions import draw_regions, has_timed_regions, load_regions, norm_region_styles, norm_regions, region_label_rects
from .map_relief import draw_animated_curved_route, draw_theater_frame, paint_clean_dark_chart
from .map_styles import PaperMapStyle
from .map_tracks import draw_track, draw_zone, norm_tracks, norm_zones
from .map_vellum import draw_vellum_legend, paint_vellum_chart
from .map_view import descend_window, fill_window, tilt_quad, validate_map_view

__all__ = ["MapPlate"]

def _norm_place(p: dict | tuple) -> dict:
    if isinstance(p, tuple):
        lon, lat, side = (p[1] if len(p) > 1 else 0.0), (p[2] if len(p) > 2 else 0.0), (p[3] if len(p) > 3 else "l")
        return {"name": str(p[0]), "lon": float(lon), "lat": float(lat), "side": str(side), "tier": "major"}
    tier = str(p.get("tier", "major"))
    if tier not in TIER_NAMES:
        raise VidkitError(f"invalid place tier {tier!r}", fix="use 'major', 'minor' or 'sea'")
    return {"name": str(p.get("name", "")), "lon": float(p.get("lon", 0.0)), "lat": float(p.get("lat", 0.0)),
            "side": str(p.get("side", "l")), "tier": tier, "note": str(p.get("note", "")).strip()}

def _norm_route(pts: Sequence[dict | tuple]) -> tuple[tuple[float, float], ...]:
    return tuple((float(p[0]), float(p[1])) if isinstance(p, (tuple, list)) else (float(p["lon"]), float(p["lat"])) for p in pts)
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
                 route_span: tuple[float, float] | None = None, relief: bool = True, style: MapStyle | None = None,
                 tracks: Sequence[dict] = (), zones: Sequence[dict] = (), fill: bool = False, descend_from: tuple[float, float, float, float] | None = None,
                 label_scale: float = 1.0, subtitle_top: float | None = None, tilt: bool = True,
                 border_colour: tuple[int, int, int] | None = None, border_width: float | None = None,
                 regions: Sequence[dict] = (), region_datasets: Sequence[str] = (),
                 region_styles: dict | None = None, region_name_prop: str = "name",
                 land_dataset: str = "ne_50m_land.geojson", border_dataset: str = "ne_50m_admin_0_boundary_lines_land.geojson",
                 legend: Sequence[dict] = ()) -> None:
        validate_map_view(window, border_policy, zoom_from, descend_from, bool(tracks or zones))
        self._span, self._window, self._map_source = Span.from_value(span), window, map_source
        self._places, self._route = tuple(_norm_place(p) for p in places), _norm_route(route)
        self._rivers, self._border_policy = tuple(str(r) for r in rivers), border_policy
        self._fig, self._title, self._subtitle = fig.strip(), title.strip(), subtitle.strip()
        self._footer, self._source, self._route_label = footer.strip(), source.strip(), route_label.strip()
        self._map_box, self._edge, self._graticule, self._scale_bar = map_box, edge, graticule, scale_bar
        self._push, self._style = float(push), (style if style is not None else PaperMapStyle())
        if not self._push > -1.0:
            raise VidkitError("FX-08 push must be above -1", fix="use a small negative value, such as -0.1, to pull out")
        self._zoom_from, self._route_span, self._relief, self._route_prog = zoom_from, route_span, bool(relief), 1.0
        self._tracks, self._zones, self._fill, self._descend_from, self._final = norm_tracks(tracks), norm_zones(zones), bool(fill), descend_from, window
        self._label_scale, self._subtitle_top, self._tilt = max(0.5, float(label_scale)), subtitle_top, bool(tilt)
        self._border_colour = tuple(int(c) for c in border_colour) if border_colour is not None else None
        self._border_width = float(border_width) if border_width is not None else None
        self._regions, self._region_datasets = norm_regions(regions), tuple(str(d) for d in region_datasets)
        self._region_styles, self._region_name_prop = norm_region_styles(region_styles), str(region_name_prop)
        self._land_dataset, self._border_dataset = str(land_dataset), str(border_dataset)
        self._legend = tuple({"style": str(x.get("style", "gold")), "label": str(x.get("label", ""))} for x in legend)
        if self._region_datasets and self._map_source is None:
            raise VidkitError("region_datasets requires map_source", fix="pass map_source=CachedNaturalEarthSource(...)")
        self._zone_time, self._cache, self._regions_loaded = 0.0, OrderedDict(), None

    def __scene_cache_fingerprint__(self) -> dict:
        """Exclude mutable draw caches and attach candidate map data paths for VK-145."""
        fields = {key: value for key, value in vars(self).items() if key not in {"_map_source", "_cache", "_regions_loaded", "_zone_time"}}
        if self._map_source is not None:
            datasets = {self._land_dataset, *self._region_datasets}
            if self._border_policy != "none":
                datasets.add(self._border_dataset)
            candidates = {dataset: self._map_source.fingerprint_paths(dataset) for dataset in sorted(datasets)}
            if any(paths and not any(path.exists() for path in paths) for paths in candidates.values()):
                raise SceneError("map dataset is missing locally and may be fetched during drawing", scene="map",
                                 fix="render the map once to fetch its datasets, then rebuild with scene cache")
            paths = tuple(path for dataset in sorted(datasets) for path in candidates[dataset] if path.exists())
            fields["_map_data_files"] = paths
            fields["_map_data"] = tuple((dataset, self._map_source.fingerprint_data(dataset)) for dataset in sorted(datasets))
        elif isinstance(self._map_source, type(None)):
            fields["_map_data"] = None
        return fields

    @property
    def span(self) -> Span:
        return self._span

    @property
    def moving(self) -> bool:
        return (self._push != 0 or self._zoom_from is not None or self._route_span is not None or self._descend_from is not None
                or any(z["start"] is not None or z["until"] is not None for z in self._zones)
                or has_timed_regions(self._regions, self._region_styles))

    @property
    def source(self) -> str:
        return self._source

    @property
    def text(self) -> str:
        parts = [self._fig, self._title, self._subtitle, self._route_label]
        parts.extend(p["name"] for p in self._places)
        parts.extend(t["label"] for t in self._tracks)
        parts.extend(z["label"] for z in self._zones)
        parts.extend(r["label"] for r in self._regions)
        return " ".join(p for p in parts if p)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        w, h = size
        return Rect(round(w * 0.05), round(h * 0.12), round(w * 0.95), round(h * 0.92))

    def _box_coords(self, w: int, h: int) -> tuple[float, float, float, float]:
        x0, y0, x1, y1 = self._box_raw(w, h)
        if self._subtitle_top is not None and not self._fill:
            y1 = max(y0 + 1, min(y1, self._subtitle_top * h - 0.04 * h))      # the axis labels under the box need about 4% of the frame height
        return (x0, y0, x1, y1)

    def _box_raw(self, w: int, h: int) -> tuple[float, float, float, float]:
        if self._fill:
            return (0.0, 0.0, float(w), float(h))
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
        lon0, lon1, lat0, lat1 = self._eff_window(size)
        ratio = (lon1 - lon0) * math.cos(math.radians((lat0 + lat1) / 2)) / (lat1 - lat0)
        bw, bh = bx1 - bx0, by1 - by0
        nw, nh = (bh * ratio, bh) if bw / bh > ratio else (bw, bw / ratio)
        cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
        return (cx - nw / 2, cy - nh / 2, cx + nw / 2, cy + nh / 2)

    def _eff_window(self, size: tuple[int, int]) -> tuple[float, float, float, float]:
        return fill_window(self._window, size) if self._fill else self._window

    def window_at(self, t: float) -> tuple[float, float, float, float]:
        """The window shown at `t`: the descent from `descend_from` (wide) to `window` (tight) over the span, then the slow `push` closing in on the centre.

        >>> MapPlate((0.0, 4.0), (100.0, 110.0, 10.0, 20.0), descend_from=(90.0, 120.0, 0.0, 30.0)).window_at(0.0)
        (90.0, 120.0, 0.0, 30.0)
        """
        u = min(1.0, max(0.0, (t - self._span[0]) / max(self._span[1] - self._span[0], 1e-6)))
        base = descend_window(self._descend_from, self._window, u) if self._descend_from is not None else self._window
        if not self._push:
            return base
        f = 1.0 / (1.0 + self._push * u)
        l0, l1, a0, a1 = base
        cx, cy, hw, hh = (l0 + l1) / 2, (a0 + a1) / 2, (l1 - l0) / 2 * f, (a1 - a0) / 2 * f
        return (cx - hw, cx + hw, cy - hh, cy + hh)

    def _names_amount(self) -> float:
        """Place-name reveal factor during a descent (hidden far out, full under 1.5x final width)."""
        if self._descend_from is None:
            return 1.0
        return min(1.0, max(0.0, (3.0 - (self._window[1] - self._window[0]) / (self._final[1] - self._final[0])) / 1.5))

    def point_xy(self, size: tuple[int, int], lon: float, lat: float) -> tuple[float, float]:
        """Longitude and latitude mapped to frame pixel coordinates for the base window.

        >>> MapPlate((0.0, 4.0), (100.0, 110.0, 10.0, 20.0)).point_xy((100, 100), 100.0, 20.0)[1] < 50
        True
        """
        return self._to_xy(size)(lon, lat)

    def slab(self, size: tuple[int, int]) -> tuple[float, float, float, float]:
        """Rectangle of the plate itself (whole frame when fill=True)."""
        w, h = size
        return (0.0, 0.0, float(w), float(h)) if self._fill else (round(w * 0.05), round(h * 0.12), round(w * 0.95), round(h * 0.92))

    def _to_xy(self, size: tuple[int, int]):
        x0, y0, x1, y1 = self.fitted_box(size)
        lon0, lon1, lat0, lat1 = self._eff_window(size)
        kx, ky = (x1 - x0) / (lon1 - lon0), (y1 - y0) / (lat1 - lat0)
        return lambda lon, lat: (x0 + (lon - lon0) * kx, y0 + (lat1 - lat) * ky)

    def label_rects(self, size: tuple[int, int], ctx: Ctx | None) -> list[tuple[float, float, float, float]]:
        """The boxes of the place names as they are drawn, in the order of `places`.

        >>> MapPlate((0.0, 4.0), (103.0, 128.0, 27.0, 42.0)).label_rects((1920, 1080), None)
        []
        """
        if not self._places or ctx is None:
            return []
        k = size[0] / ctx.theme.reference_width
        return [(r.x0, r.y0, r.x1, r.y1) for _, r in places_rects(self._places, self._to_xy(size), ctx, self._style, k, self._label_scale)]

    def text_rects(self, ctx: Ctx, size: tuple[int, int]) -> list[tuple[str, Rect]]:
        """Bounding rects of vector text labels on the map plate: places, regions, heading, footer."""
        w, h, k = size[0], size[1], size[0] / ctx.theme.reference_width
        pad, side = max(20, round(30 * k)), (size[0] > size[1] and not self._fill)
        head = (round(w * 0.58 + pad) if side else round(w * 0.08), round(h * 0.18) if side else round(h * (0.07 if self._fill else 0.15)))
        to_xy = self._to_xy(size)
        items = (places_rects(self._places, to_xy, ctx, self._style, k, self._label_scale)
                 + region_label_rects(self._resolved_regions(), self._eff_window(size), to_xy, ctx, k * min(self._label_scale, 1.5)))
        return items + heading_rects(ctx, (self._fig, self._title, self._subtitle, self._footer), size, head, round(h * (0.05 if self._fill else 0.89)), k)

    def _draw_land(self, d: ImageDraw.ImageDraw, ctx: Ctx, to_xy, a: float, k: float) -> None:
        if self._map_source is None:
            return
        lon0, lon1, lat0, lat1 = self._window
        land_fill = self._style.land_fill(ctx.theme) + (round(255 * a),)
        coast_col = self._style.coastline(ctx.theme) + (round(220 * a),)
        rw = max(1, round(ctx.theme.rule_weight * k))
        dark = self._style.tidy_ticks()
        for feat in self._map_source.features(self._land_dataset):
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
        if self._border_policy == "dashed" and self._map_source is not None:
            draw_borders(d, ctx, self._style, self._map_source, self._border_dataset, self._window, to_xy, a, k, self._border_colour, self._border_width)

    def _draw_route_and_places(self, d: ImageDraw.ImageDraw, ctx: Ctx, size: tuple[int, int], a: float, k: float) -> None:
        to_xy, rw, kl = self._to_xy(size), max(1, round(ctx.theme.rule_weight * k)), k * self._label_scale
        route_c = self._style.route(ctx.theme) + (round(255 * a),)
        for track in self._tracks:
            draw_track(d, ctx, self._style, track, to_xy, a, kl, rw, self._route_prog)
        if len(self._route) > 1:
            if self._style.tidy_ticks() and len(self._route) == 2:
                draw_animated_curved_route(d, ctx, self._style, self._route_label, to_xy(*self._route[0]), to_xy(*self._route[1]), a, kl, rw, progress=self._route_prog)
            else:
                for i in range(len(self._route) - 1):
                    p1, p2 = to_xy(*self._route[i]), to_xy(*self._route[i + 1])
                    n = max(round(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) // max(8, round(12 * k))), 1)
                    for step in range(0, n, 2):
                        u1, u2 = step / n, (step + 1) / n
                        d.line((p1[0] + (p2[0] - p1[0]) * u1, p1[1] + (p2[1] - p1[1]) * u1, p1[0] + (p2[0] - p1[0]) * u2, p1[1] + (p2[1] - p1[1]) * u2), fill=route_c, width=max(2, rw + 1))
                draw_route_label(d, ctx, self._style, self._route_label, to_xy(*self._route[0]), to_xy(*self._route[-1]), a, kl)
        lon0, lon1, lat0, lat1 = self._window
        ap = a * self._names_amount()
        for p, rect in zip(self._places, self.label_rects(size, ctx)):
            if ap > 0 and (self._zoom_from is None or (lon0 <= p["lon"] <= lon1 and lat0 <= p["lat"] <= lat1)):
                draw_place(d, ctx, self._style, p, rect, to_xy(p["lon"], p["lat"]), ap, kl)

    def _pushed(self, t: float) -> "MapPlate":
        """A copy whose window is the one of `window_at(t)` and whose routes are drawn as far as `route_span` has run at `t`.

        >>> MapPlate((0.0, 4.0), (100.0, 110.0, 10.0, 20.0), push=1.0)._pushed(4.0)._window
        (102.5, 107.5, 12.5, 17.5)
        """
        clone = copy.copy(self)
        clone._window, clone._zone_time, clone._cache = self.window_at(t), t, OrderedDict()
        if self._route_span is not None:
            clone._route_prog = min(1.0, max(0.0, (t - self._route_span[0]) / max(self._route_span[1] - self._route_span[0], 1e-6)))
        return clone

    @property
    def static_spans(self) -> tuple[Span, ...]:
        if self.moving:
            return ()
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def _resolved_regions(self) -> tuple[dict, ...]:
        if self._regions_loaded is None:
            self._regions_loaded = load_regions(self._region_datasets, self._map_source, self._region_styles, self._region_name_prop, self._regions)
        return self._regions_loaded

    def clear_cache(self) -> None:
        self._cache.clear()
        self._regions_loaded = None

    def _paint_layer(self, size: tuple[int, int], ctx: Ctx, a: float) -> Image.Image:
        w, h = size
        k, layer = w / ctx.theme.reference_width, Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d, plate_box, rw = ImageDraw.Draw(layer), self.slab((w, h)), max(1, round(ctx.theme.rule_weight * (w / ctx.theme.reference_width)))
        if not self._fill:
            d.rounded_rectangle(plate_box, radius=0 if self._style.bevel() is not None else round(ctx.theme.corner_radius * k),
                                fill=self._style.plate_fill(ctx.theme) + (round(255 * a * ctx.theme.panel_opacity),),
                                outline=self._style.coastline(ctx.theme) + (round(220 * a),), width=rw)
        box, to_xy = self.fitted_box((w, h)), self._to_xy((w, h))
        d.rectangle(box, fill=self._style.sea_fill(ctx.theme) + (round(255 * a),), outline=self._style.ink(ctx.theme) + (round(255 * a),), width=rw)
        has_clean = self._relief and (paint_vellum_chart(layer, box, self._window, self._map_source, self._style, ctx, a, k, self._land_dataset)
                                      or paint_clean_dark_chart(layer, box, self._window, self._map_source, self._style, ctx, a, k, next(iter(self._route), None), self._land_dataset))
        if not has_clean:
            paint_sea(layer, box, self._style, ctx, a)
        self._paint_coast(layer, box, ctx, a, k, rw, has_clean)
        paint_grid(layer, box, self._window, self._style, ctx, a)
        if self._style.tidy_ticks():
            d.rectangle(box, outline=self._style.coastline(ctx.theme) + (round(195 * a),), width=rw)
            d.rectangle((box[0] + 5, box[1] + 5, box[2] - 5, box[3] - 5), outline=self._style.coastline(ctx.theme) + (round(60 * a),), width=1)
        elif self._style.textured_relief():
            d.rectangle(box, outline=self._style.ink(ctx.theme) + (round(255 * a),), width=rw)
        kl, ka = k * self._label_scale, k * min(self._label_scale, 1.25)      # the axes grow less than the names: they are many and sit side by side
        if self._graticule:
            inset = tilt_quad(size, self._style.tilt_degrees())[0][0] if self._fill and self._tilt else 0.0
            draw_graticules(d, ctx, self._style, self._window, box, a, ka, inside=self._fill, left_inset=inset)
        if self._scale_bar:
            floor = None if self._subtitle_top is None else (self._subtitle_top - 0.065) * h
            draw_scale_bar(d, ctx, self._style, self._window, box, a, ka, floor, adaptive=self._fill, inside=self._fill)
        self._draw_zones(layer, ctx, a, kl, box, to_xy)
        self._draw_route_and_places(ImageDraw.Draw(layer), ctx, (w, h), a, k)
        self._draw_labels(ImageDraw.Draw(layer), ctx, w, h, self._box_coords(w, h)[2], a, k)
        if self._style.textured_relief():
            draw_vellum_legend(d, ctx, self._style, self._legend, (w, h), a, k)
            if self._fill:
                ins = max(10, round(18 * k))
                d.rectangle((ins, ins, w - ins, h - ins), outline=(168, 138, 82, round(190 * a)), width=max(1, round(1.8 * k)))
        progress = None if self._descend_from is None else min(1.0, max(0.0, (self._zone_time - self._span.start) / self._span.duration))
        return finish_glass(layer, self._style, plate_box, k, self._tilt, self._fill, progress, a)

    def _paint_coast(self, layer: Image.Image, box, ctx: Ctx, a: float, k: float, rw: int, has_clean: bool) -> None:
        coast = Image.new("RGBA", layer.size)
        draw, to_xy = ImageDraw.Draw(coast), self._to_xy(layer.size)
        if not has_clean:
            self._draw_land(draw, ctx, to_xy, a, k)
        if regs := self._resolved_regions():
            draw_regions(coast, ctx, self._style, regs, self._window, to_xy, a, k, self._zone_time, self._names_amount(), self._label_scale)
        self._draw_borders(draw, ctx, to_xy, a, k)
        inner = (math.ceil(box[0]) + rw, math.ceil(box[1]) + rw, math.floor(box[2]) - rw + 1, math.floor(box[3]) - rw + 1)
        if inner[2] > inner[0] and inner[3] > inner[1]:
            layer.alpha_composite(coast.crop(inner), dest=inner[:2])

    def _draw_zones(self, layer: Image.Image, ctx: Ctx, a: float, k: float, box, to_xy) -> None:
        t = self._zone_time
        for zone in self._zones:
            start, until = zone["start"], zone["until"]
            if (start is None or t >= start) and (until is None or t < until):
                draw_zone(layer, ctx, self._style, zone, to_xy(zone["lon"], zone["lat"]), km_per_pixel_x(self._window, box), a, k)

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
            canvas.composite(self._pushed(t)._filled(canvas.size)._paint_layer(canvas.size, ctx, a))
            return
        if a >= 1.0:
            patch = cached_layer(self._cache, canvas.size, (ctx.theme, ctx.fonts, ctx.text, self._map_source, type(self._style)),
                                 lambda: self._filled(canvas.size)._paint_layer(canvas.size, ctx, 1.0), limit=2)
            canvas.composite(patch)
            return
        canvas.composite(self._filled(canvas.size)._paint_layer(canvas.size, ctx, a))

    def _filled(self, size: tuple[int, int]) -> "MapPlate":
        """This plate, or for a filled map a copy whose window is already widened to the frame, so every drawing helper works on the window that is shown."""
        if not self._fill:
            return self
        clone = copy.copy(self)
        clone._window, clone._final = self._eff_window(size), fill_window(self._final, size)
        return clone

    def _draw_labels(self, d: ImageDraw.ImageDraw, ctx: Ctx, w: int, h: int, x1: float, a: float, k: float) -> None:
        pad, side = max(20, round(30 * k)), (w > h and not self._fill)
        head_x = round(x1 + pad) if side else round(w * (0.036 if self._style.textured_relief() and self._fill else 0.08))
        head_y = round(h * 0.18) if side else round(h * (0.045 if self._style.textured_relief() and self._fill else (0.07 if self._fill else 0.15)))
        draw_heading(d, ctx, self._style, (self._fig, self._title, self._subtitle, self._footer), (w, h), (head_x, head_y), max(round(w * 0.95) - pad - head_x, 1),
                     round(h * (0.05 if self._fill else 0.89)), a, k)
