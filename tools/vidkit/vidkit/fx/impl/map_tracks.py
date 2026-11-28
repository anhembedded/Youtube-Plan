"""Several routes and lit zones for MapPlate: arcs, flight lines and a glowing zone (VK-72, EPIC-018H). Coordinates are drawn as given, never moved."""
from __future__ import annotations

from collections.abc import Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Ctx, VidkitError

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, measure_spaced
from .map_marks import draw_dashed_border, draw_route_label

__all__ = ["draw_track", "draw_zone", "norm_tracks", "norm_zones", "track_curve"]

TRACK_KINDS = ("arc", "line", "curve")
TRACK_STYLES = ("default", "gold", "dark", "dashed")


def norm_tracks(tracks: Sequence[dict]) -> tuple[dict, ...]:
    """Checked tracks: each has `points` (`[lon, lat]`, two or more), a `kind` (`arc`, `line`, or `curve` spline), an optional `style`, an optional `label` and `bend`.

    >>> norm_tracks([{"points": [[1, 1], [2, 2]]}])[0]["kind"]
    'arc'
    """
    out = []
    for i, t in enumerate(tracks):
        pts = tuple((float(p[0]), float(p[1])) for p in t.get("points", ()))
        if len(pts) < 2:
            raise VidkitError(f"track {i} has {len(pts)} point(s)", fix="give every track at least two [lon, lat] points")
        kind = str(t.get("kind", "arc" if len(pts) == 2 else "line"))
        if kind not in TRACK_KINDS:
            raise VidkitError(f"track {i} has unknown kind {kind!r}", fix="use 'arc', 'line' or 'curve'")
        tstyle = str(t.get("style", "default"))
        if tstyle not in TRACK_STYLES:
            raise VidkitError(f"track {i} has unknown style {tstyle!r}", fix="use 'default', 'gold', 'dark' or 'dashed'")
        out.append({"points": pts, "kind": kind, "style": tstyle, "label": str(t.get("label", "")).strip(), "bend": float(t.get("bend", 0.2))})
    return tuple(out)


def norm_zones(zones: Sequence[dict]) -> tuple[dict, ...]:
    """Checked lit zones: location and radius, with optional label, RGB colour and scene-time visibility.

    >>> norm_zones([{"lon": 1, "lat": 2, "radius_km": 50}])[0]["radius_km"]
    50.0
    """
    out = []
    for i, z in enumerate(zones):
        radius = float(z.get("radius_km", 0.0))
        if radius <= 0:
            raise VidkitError(f"zone {i} has radius_km {radius}", fix="give every zone a radius_km above 0")
        colour = z.get("colour")
        if colour is not None and (not isinstance(colour, (list, tuple)) or len(colour) != 3 or any(type(v) is not int or not 0 <= v <= 255 for v in colour)):
            raise VidkitError(f"zone {i} has invalid colour {colour!r}", fix="give three RGB integers from 0 to 255")
        start, until = z.get("start"), z.get("until")
        if start is not None and until is not None and until <= start:
            raise VidkitError(f"zone {i} ends before it starts", fix="give an until after start")
        out.append({"lon": float(z.get("lon", 0.0)), "lat": float(z.get("lat", 0.0)), "radius_km": radius,
                    "label": str(z.get("label", "")).strip(), "colour": tuple(colour) if colour is not None else None,
                    "start": start, "until": until})
    return tuple(out)


def _catmull_rom(pts: list[tuple[float, float]], n_sub: int = 24) -> list[tuple[float, float]]:
    if len(pts) < 2:
        return pts
    res, ext = [], [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for s in range(n_sub):
            t = s / n_sub
            t2, t3 = t * t, t * t * t
            x = 0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            res.append((x, y))
    res.append(pts[-1])
    return res


def track_curve(track: dict, to_xy, steps: int = 48) -> list[tuple[float, float]]:
    """The track in frame pixels: a quadratic arc for `arc`, Catmull-Rom spline for `curve`, or straight segments for `line`.

    >>> track_curve({"kind": "line", "points": ((0, 0), (1, 1)), "bend": 0}, lambda lo, la: (lo, la))
    [(0, 0), (1, 1)]
    """
    pts = [to_xy(*p) for p in track["points"]]
    if track["kind"] == "line":
        return pts
    if track["kind"] == "curve":
        return _catmull_rom(pts)
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    mx, my, dx, dy = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    ctrl = (mx - dy * track["bend"], my + dx * track["bend"])
    return [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * ctrl[0] + u ** 2 * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * ctrl[1] + u ** 2 * y1)
            for u in (i / steps for i in range(steps + 1))]


def _part(curve: list[tuple[float, float]], progress: float) -> list[tuple[float, float]]:
    """The first `progress` of a polyline by length."""
    if progress >= 1.0:
        return curve
    lens = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(curve, curve[1:])]
    reach, out = sum(lens) * max(progress, 0.0), [curve[0]]
    for (a, b), n in zip(zip(curve, curve[1:]), lens):
        if reach >= n:
            out.append(b)
            reach -= n
        else:
            f = reach / n if n else 0.0
            out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
            break
    return out


def _draw_styled_track(d: ImageDraw.ImageDraw, ctx: Ctx, curve: list[tuple[float, float]], tstyle: str, a: float, k: float, progress: float) -> bool:
    if tstyle == "default":
        return False
    kv = min(k, d.im.size[1] / ctx.theme.reference_width) if hasattr(d, "im") and d.im is not None else min(k, 1.0)
    if tstyle == "gold":
        d.line(curve, fill=(76, 52, 16, round(200 * a)), width=max(4, round(7.0 * kv)), joint="curve")
        d.line(curve, fill=(198, 144, 38, round(255 * a)), width=max(2, round(4.5 * kv)), joint="curve")
        if 0.0 < progress < 0.99:
            r, (hx, hy) = max(4, round(5.5 * kv)), curve[-1]
            d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=(156, 46, 30, round(255 * a)), outline=(248, 238, 214, round(255 * a)), width=max(1, round(1.5 * kv)))
    elif tstyle == "dark":
        d.line(curve, fill=(32, 28, 24, round(225 * a)), width=max(2, round(2.5 * kv)), joint="curve")
    else:
        draw_dashed_border(d, curve, (148, 42, 34, round(235 * a)), max(2, round(2.5 * kv)), max(5.0, 7.0 * kv), max(4.0, 5.0 * kv))
    return True


def draw_track(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, track: dict, to_xy, a: float, k: float, rw: int, progress: float = 1.0) -> None:
    """One track in the style's route colour (or named vellum style `gold`/`dark`/`dashed`); draws curved/stepwise paths with optional label.

    >>> draw_track.__name__
    'draw_track'
    """
    col = style.route(ctx.theme) + (round(245 * a),)
    curve = _part(track_curve(track, to_xy), progress)
    if len(curve) < 2:
        return
    if not _draw_styled_track(d, ctx, curve, track.get("style", "default"), a, k, progress):
        width = max(2, rw)
        if track["kind"] == "arc":
            for i in range(0, len(curve) - 1, 2):
                d.line((curve[i], curve[i + 1]), fill=col, width=width)
        else:
            d.line(curve, fill=col, width=width, joint="curve")
            r = max(3, round(4 * k))
            for p in curve[:-1]:
                d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)
        p0 = curve[0]
        for rr, alp in ((round(13 * k), 80), (round(7 * k), 150)):
            d.ellipse((p0[0] - rr, p0[1] - rr, p0[0] + rr, p0[1] + rr), outline=style.route(ctx.theme) + (round(alp * a),), width=max(1, round(1.5 * k)))
        (xa, ya), (xb, yb) = curve[-2], curve[-1]
        ang, al = math.atan2(yb - ya, xb - xa), max(9, round(11 * k))
        d.polygon([(xb, yb), (xb - al * math.cos(ang - 0.45), yb - al * math.sin(ang - 0.45)), (xb - al * math.cos(ang + 0.45), yb - al * math.sin(ang + 0.45))], fill=col)
    if track["label"] and progress >= 0.5:
        i = len(curve) // 2
        mid, (ax, ay), (bx, by) = curve[i], curve[max(i - 1, 0)], curve[min(i + 1, len(curve) - 1)]
        n = math.hypot(bx - ax, by - ay) or 1.0
        nx, ny = (ay - by) / n, (bx - ax) / n
        nx, ny = (nx, ny) if ny <= 0 else (-nx, -ny)
        sx, sy = mid[0] + nx * 30 * k, mid[1] + ny * 30 * k
        draw_route_label(d, ctx, style, track["label"], (sx - 10, sy), (sx + 10, sy), a, k)


def _draw_matte_zone(layer: Image.Image, xy: tuple[float, float], r: int, col: tuple[int, int, int], fill_a: float, a: float, k: float) -> None:
    ov = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    r2, clamped = max(3, round(r * 0.65)), min(1.0, max(0.0, float(fill_a)))
    edge_col = (min(255, round(col[0] * 0.9)), min(255, round(col[1] * 0.88)), min(255, round(col[2] * 0.8)))
    od.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=col + (round(255 * clamped * a),), outline=edge_col + (round(115 * a),), width=max(1, round(k)))
    od.ellipse((xy[0] - r2, xy[1] - r2, xy[0] + r2, xy[1] + r2), fill=col + (round(255 * clamped * 0.78 * a),))
    layer.alpha_composite(ov)


def draw_zone(layer: Image.Image, ctx: Ctx, style: MapStyle, zone: dict, xy: tuple[float, float], km_px: float, a: float, k: float) -> None:
    """A lit zone: a matte translucent Contact Sphere when `style.zone_fill_alpha()` is set, or a soft radial glow otherwise.

    >>> draw_zone.__name__
    'draw_zone'
    """
    r = max(6, round(zone["radius_km"] * km_px))
    col = zone.get("colour") or style.zone_colour(ctx.theme) or style.bloom() or style.route(ctx.theme)
    fill_a = style.zone_fill_alpha()
    if fill_a is not None:
        _draw_matte_zone(layer, xy, r, col, fill_a, a, k)
    else:
        mask = Image.radial_gradient("L").resize((2 * r, 2 * r)).point(lambda v: round(max(0.0, 1.0 - v / 181.0) ** 1.5 * 0.65 * 255 * a))      # 181 is the gradient value at the edge of the disc
        disc = Image.new("RGBA", (2 * r, 2 * r), col + (0,))
        disc.putalpha(mask)
        x, y = round(xy[0]) - r, round(xy[1]) - r
        layer.alpha_composite(disc, dest=(max(x, 0), max(y, 0)), source=(max(-x, 0), max(-y, 0)))
        ImageDraw.Draw(layer).ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), outline=col + (round(170 * a),), width=max(1, round(1.5 * k)))
    if zone["label"]:
        font = ctx.fonts.load_role("sans_bold", max(12, round(14 * k)))
        draw_spaced(ImageDraw.Draw(layer), (xy[0] - measure_spaced(zone["label"].upper(), font, 0.14) / 2, xy[1] + r + max(4, round(6 * k))), zone["label"].upper(), font,
                    style.ink(ctx.theme) + (round(235 * a),), 0.14)
