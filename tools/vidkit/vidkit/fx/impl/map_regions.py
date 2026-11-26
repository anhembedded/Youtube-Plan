"""Pure administrative province polygon helpers for FX-08 MapPlate (VK-89, PRO-008)."""
from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Ctx, MapSource, Rect, VidkitError

from ..contracts.map_style import MapStyle
from .map_marks import draw_dashed_border, label_font

__all__ = [
    "draw_regions",
    "geojson_regions",
    "has_timed_regions",
    "load_regions",
    "norm_region_styles",
    "norm_regions",
    "region_label_rects",
]

_DEFAULT_PALETTE = (
    (168, 62, 52), (58, 112, 152), (186, 138, 56), (76, 132, 98),
    (138, 86, 146), (180, 96, 56), (62, 138, 142), (144, 128, 64),
)


def _num(val: object, field: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise VidkitError(f"region {field} {val!r} is not a number", fix=f"provide a numeric {field}")
    fval = float(val)
    if not math.isfinite(fval):
        raise VidkitError(f"region {field} {val!r} is not finite", fix=f"provide a finite numeric {field}")
    return fval


def _norm_colour(value: object, field: str) -> tuple[int, int, int] | None:
    if value is None:
        return None
    if not isinstance(value, (list, tuple)) or len(value) != 3 or any(type(v) is not int or not 0 <= v <= 255 for v in value):
        raise VidkitError(f"region {field} {value!r} is invalid", fix="give three RGB integers from 0 to 255")
    return (int(value[0]), int(value[1]), int(value[2]))


def _norm_ring(pts: object) -> tuple[tuple[float, float], ...]:
    if not isinstance(pts, Sequence) or isinstance(pts, (str, bytes)):
        raise VidkitError("region ring is not a coordinate list", fix="give [[lon, lat], ...] coordinates")
    ring = tuple((_num(p[0], "lon"), _num(p[1], "lat")) for p in pts)
    if len(ring) < 3:
        raise VidkitError(f"region ring has {len(ring)} point(s)", fix="give every region polygon at least three [lon, lat] points")
    return ring


def _norm_span(entry: Mapping[str, object]) -> tuple[float | None, float | None]:
    raw_s, raw_u = entry.get("start"), entry.get("until")
    s = _num(raw_s, "start") if raw_s is not None else None
    u = _num(raw_u, "until") if raw_u is not None else None
    if s is not None and u is not None and u <= s:
        raise VidkitError("region ends before it starts", fix="give an until after start")
    return s, u


def _norm_style_fields(r: Mapping[str, object]) -> dict:
    alpha = _num(r["fill_alpha"], "fill_alpha") if "fill_alpha" in r else 0.34
    if not 0.0 <= alpha <= 1.0:
        raise VidkitError(f"region fill_alpha {alpha} outside [0, 1]", fix="use a fill_alpha from 0.0 to 1.0")
    bw = _num(r["border_width"], "border_width") if "border_width" in r else 1.6
    if bw <= 0:
        raise VidkitError(f"region border_width {bw} must be positive", fix="use a positive border_width")
    s, u = _norm_span(r)
    llon = _num(r["label_lon"], "label_lon") if "label_lon" in r and r["label_lon"] is not None else None
    llat = _num(r["label_lat"], "label_lat") if "label_lat" in r and r["label_lat"] is not None else None
    return {
        "colour": _norm_colour(r.get("colour"), "colour"),
        "border_colour": _norm_colour(r.get("border_colour"), "border_colour"),
        "fill_alpha": alpha, "border_width": bw, "dashed": r.get("dashed"),
        "label": str(r.get("label", "")).strip(),
        "label_lon": llon, "label_lat": llat, "start": s, "until": u,
    }


def _norm_one_region(r: object) -> dict:
    if not isinstance(r, Mapping):
        raise VidkitError("region entry must be an object", fix="give a dict with name and points/rings")
    raw_rings = r.get("rings") if "rings" in r else ([r["points"]] if "points" in r else ())
    if not raw_rings:
        raise VidkitError("region entry has no rings or points", fix="provide 'points' or 'rings' of [lon, lat] coordinates")
    rings = tuple(_norm_ring(pts) for pts in raw_rings)
    raw_holes = r.get("holes") or ()
    holes = tuple(tuple(_norm_ring(h) for h in hs) for hs in raw_holes) + ((),) * max(0, len(rings) - len(raw_holes))
    return {"name": str(r.get("name", "")).strip(), "rings": rings, "holes": holes[:len(rings)], **_norm_style_fields(r)}


def norm_regions(regions: Sequence[dict]) -> tuple[dict, ...]:
    """Validate and normalize administrative polygon region entries.

    >>> norm_regions([{"name": "Long An", "points": [[0, 0], [1, 0], [1, 1]]}])[0]["name"]
    'Long An'
    """
    return tuple(_norm_one_region(r) for r in regions)


def norm_region_styles(styles: Mapping[str, dict] | None) -> dict[str, dict]:
    """Validate optional per-province style overrides keyed by region name.

    >>> norm_region_styles({"Long An": {"colour": [192, 57, 43]}})["Long An"]["colour"]
    (192, 57, 43)
    """
    if styles is None:
        return {}
    if not isinstance(styles, Mapping):
        raise VidkitError("region_styles must be a mapping", fix="provide a dict mapping region names to style objects")
    out: dict[str, dict] = {}
    for name, s in styles.items():
        if not isinstance(s, Mapping):
            raise VidkitError(f"region style for {name!r} must be a dict", fix="give colour/fill_alpha/label fields")
        normed = _norm_style_fields(s)
        out[str(name).strip()] = {k: normed[k] for k in s if k in normed}
    return out


def has_timed_regions(regions: Sequence[dict], region_styles: Mapping[str, dict]) -> bool:
    """Return True if any inline region or region_styles override carries a start or until cue.

    >>> has_timed_regions((), {"Long An": {"start": 1.0}})
    True
    """
    return (any(r.get("start") is not None or r.get("until") is not None for r in regions)
            or any(s.get("start") is not None or s.get("until") is not None for s in region_styles.values()))


def _feature_parts(geom: Mapping[str, object]) -> list[tuple[list, list[list]]]:
    gtype, coords = geom.get("type"), geom.get("coordinates") or ()
    if gtype == "Polygon" and coords:
        return [(coords[0], list(coords[1:]))]
    if gtype == "MultiPolygon":
        return [(poly[0], list(poly[1:])) for poly in coords if poly]
    return []


def _feature_name(props: Mapping[str, object], name_prop: str) -> str:
    for key in (name_prop, "name", "Name", "NAME", "TinhThanh"):
        val = props.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    return ""


def geojson_regions(features: Sequence[dict], styles: dict[str, dict] | None = None, name_prop: str = "name") -> tuple[dict, ...]:
    """Extract normalized region dicts (including interior holes) from GeoJSON features and merge styles.

    >>> feats = [{"properties": {"name": "A"}, "geometry": {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 0]]]}}]
    >>> geojson_regions(feats)[0]["name"]
    'A'
    """
    styled = styles or {}
    default_st = styled.get("*", {})
    out = []
    for feat in features:
        parts = _feature_parts(feat.get("geometry") or {})
        if not parts:
            continue
        name = _feature_name(feat.get("properties") or {}, name_prop)
        ov = {**default_st, **styled.get(name, {})}
        out.append(_norm_one_region({"name": name, "rings": [p[0] for p in parts], "holes": [p[1] for p in parts], **ov}))
    return tuple(out)


def load_regions(datasets: Sequence[str], map_source: MapSource | None, styles: dict[str, dict],
                 name_prop: str, inline: tuple[dict, ...]) -> tuple[dict, ...]:
    """Load region polygons from named map datasets and append inline region overrides.

    >>> load_regions((), None, {}, "name", ())
    ()
    """
    if not datasets:
        return inline
    if map_source is None:
        raise VidkitError("region_datasets requires a map_source", fix="provide CachedNaturalEarthSource or remove region_datasets")
    loaded: list[dict] = []
    for ds in datasets:
        loaded.extend(geojson_regions(map_source.features(ds), styles, name_prop))
    return tuple(loaded) + inline


def _in_window(ring: tuple[tuple[float, float], ...], win: tuple[float, float, float, float]) -> bool:
    lon0, lon1, lat0, lat1 = win
    return not (max(p[0] for p in ring) < lon0 - 1 or min(p[0] for p in ring) > lon1 + 1
                or max(p[1] for p in ring) < lat0 - 1 or min(p[1] for p in ring) > lat1 + 1)


def _draw_outline(draw: ImageDraw.ImageDraw, pts: list[tuple[float, float]], dashed: bool,
                  b_col: tuple[int, ...], bw: int, k: float) -> None:
    if dashed:
        draw_dashed_border(draw, pts + [pts[0]], b_col, bw, max(8.0, 11.0 * k), max(5.0, 7.0 * k))
    else:
        draw.line(pts + [pts[0]], fill=b_col, width=bw)


def _draw_one_region(coast: Image.Image, draw: ImageDraw.ImageDraw, reg: dict, idx: int, style: MapStyle,
                     win: tuple[float, float, float, float], to_xy: Callable, a: float, k: float) -> None:
    col = reg["colour"] if reg["colour"] is not None else _DEFAULT_PALETTE[idx % len(_DEFAULT_PALETTE)]
    fill_a = round(255 * a * reg["fill_alpha"])
    b_col = (reg["border_colour"] or col) + (round(230 * a),)
    bw = max(1, round(reg["border_width"] * k))
    dashed = style.tidy_ticks() if reg["dashed"] is None else bool(reg["dashed"])
    holes_seq = reg.get("holes") or ((),) * len(reg["rings"])
    for ring, ring_holes in zip(reg["rings"], holes_seq):
        if not _in_window(ring, win):
            continue
        pts = [to_xy(c[0], c[1]) for c in ring]
        h_pts = [[to_xy(c[0], c[1]) for c in h] for h in ring_holes]
        if fill_a > 0:
            if h_pts:
                mask = Image.new("L", coast.size, 0)
                md = ImageDraw.Draw(mask)
                md.polygon(pts, fill=fill_a)
                for hp in h_pts:
                    md.polygon(hp, fill=0)
                fill_img = Image.new("RGBA", coast.size, col + (0,))
                fill_img.putalpha(mask)
                coast.alpha_composite(fill_img)
            else:
                draw.polygon(pts, fill=col + (fill_a,))
        _draw_outline(draw, pts, dashed, b_col, bw, k)
        for hp in h_pts:
            _draw_outline(draw, hp, dashed, b_col, bw, k)


def _label_box(reg: dict, win: tuple[float, float, float, float], to_xy: Callable, ctx: Ctx, scale_k: float) -> tuple[float, float, float, float] | None:
    if not reg["label"] or not any(_in_window(r, win) for r in reg["rings"]):
        return None
    ring = reg["rings"][0]
    lon = reg["label_lon"] if reg["label_lon"] is not None else sum(p[0] for p in ring) / len(ring)
    lat = reg["label_lat"] if reg["label_lat"] is not None else sum(p[1] for p in ring) / len(ring)
    cx, cy = to_xy(lon, lat)
    font = label_font(ctx, "minor", scale_k)
    tw = font.getlength(reg["label"])
    return (cx - tw / 2, cy - font.size / 2, cx + tw / 2, cy + font.size / 2)


def region_label_rects(regions: Sequence[dict], win: tuple[float, float, float, float], to_xy: Callable,
                       ctx: Ctx, scale_k: float) -> list[tuple[str, Rect]]:
    """Return bounding Rects of all in-window region labels for HUD/text overlap checks.

    >>> region_label_rects((), (0, 1, 0, 1), lambda x, y: (x, y), None, 1.0)
    []
    """
    out: list[tuple[str, Rect]] = []
    for reg in regions:
        if (box := _label_box(reg, win, to_xy, ctx, scale_k)) is not None:
            out.append((reg["label"], Rect(round(box[0]), round(box[1]), round(box[2]), round(box[3]))))
    return out


def _draw_region_label(draw: ImageDraw.ImageDraw, reg: dict, win: tuple[float, float, float, float],
                       ctx: Ctx, style: MapStyle, to_xy: Callable, a: float, scale_k: float) -> None:
    if a <= 0 or (box := _label_box(reg, win, to_xy, ctx, scale_k)) is None:
        return
    tx, ty = box[0], box[1]
    font = label_font(ctx, "minor", scale_k)
    col, bg = style.ink(ctx.theme) + (round(255 * a),), style.sea_fill(ctx.theme) + (round(200 * a * a),)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        draw.text((tx + dx, ty + dy), reg["label"], font=font, fill=bg)
    draw.text((tx, ty), reg["label"], font=font, fill=col)


def draw_regions(coast: Image.Image, ctx: Ctx, style: MapStyle, regions: Sequence[dict],
                 win: tuple[float, float, float, float], to_xy: Callable, a: float, k: float,
                 t: float, names_a: float, label_scale: float = 1.0) -> None:
    """Draw administrative province polygons and labels onto the map coast canvas.

    >>> draw_regions.__name__
    'draw_regions'
    """
    draw = ImageDraw.Draw(coast)
    active = [(idx, reg) for idx, reg in enumerate(regions)
              if (reg["start"] is None or t >= reg["start"]) and (reg["until"] is None or t < reg["until"])]
    for idx, reg in active:
        _draw_one_region(coast, draw, reg, idx, style, win, to_xy, a, k)
    for _, reg in active:
        _draw_region_label(draw, reg, win, ctx, style, to_xy, a * names_a, k * min(max(0.5, label_scale), 1.5))
