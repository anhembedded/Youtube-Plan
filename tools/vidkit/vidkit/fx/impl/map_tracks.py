"""Several routes and lit zones for MapPlate: arcs, flight lines and a glowing zone (VK-72, EPIC-018H). Coordinates are drawn as given, never moved."""
from __future__ import annotations

from collections.abc import Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Ctx, VidkitError

from ..contracts.map_style import MapStyle
from .drawing import draw_spaced, measure_spaced
from .map_marks import draw_route_label

__all__ = ["draw_track", "draw_zone", "norm_tracks", "norm_zones", "track_curve"]

TRACK_KINDS = ("arc", "line")


def norm_tracks(tracks: Sequence[dict]) -> tuple[dict, ...]:
    """Checked tracks: each has `points` (`[lon, lat]`, two or more), a `kind` (`arc` bends between the first and last point, `line` goes through every point; default
    by the number of points), an optional `label` and, for an arc, a `bend` (signed fraction of the chord, 0.2 default).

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
            raise VidkitError(f"track {i} has unknown kind {kind!r}", fix="use 'arc' or 'line'")
        out.append({"points": pts, "kind": kind, "label": str(t.get("label", "")).strip(), "bend": float(t.get("bend", 0.2))})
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


def track_curve(track: dict, to_xy, steps: int = 48) -> list[tuple[float, float]]:
    """The track in frame pixels: a quadratic arc for an `arc`, the points themselves for a `line`.

    >>> track_curve({"kind": "line", "points": ((0, 0), (1, 1)), "bend": 0}, lambda lo, la: (lo, la))
    [(0, 0), (1, 1)]
    """
    pts = [to_xy(*p) for p in track["points"]]
    if track["kind"] == "line":
        return pts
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


def draw_track(d: ImageDraw.ImageDraw, ctx: Ctx, style: MapStyle, track: dict, to_xy, a: float, k: float, rw: int, progress: float = 1.0) -> None:
    """One track in the style's route colour: an arc is dashed with rings at its origin and an arrowhead, a line is solid with a dot at each point; the label sits in a pill
    at the middle of the drawn part.

    >>> draw_track.__name__
    'draw_track'
    """
    col = style.route(ctx.theme) + (round(245 * a),)
    curve = _part(track_curve(track, to_xy), progress)
    if len(curve) < 2:
        return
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
        nx, ny = (ay - by) / n, (bx - ax) / n                       # the normal of the track at the label, turned to point up the frame
        nx, ny = (nx, ny) if ny <= 0 else (-nx, -ny)
        sx, sy = mid[0] + nx * 30 * k, mid[1] + ny * 30 * k      # set the pill beside the line so it does not hide it
        draw_route_label(d, ctx, style, track["label"], (sx - 10, sy), (sx + 10, sy), a, k)


def draw_zone(layer: Image.Image, ctx: Ctx, style: MapStyle, zone: dict, xy: tuple[float, float], km_px: float, a: float, k: float) -> None:
    """A lit zone: a soft disc of the style's bloom colour that is brightest at the centre, a thin ring at its edge and its label under it.

    >>> draw_zone.__name__
    'draw_zone'
    """
    r = max(6, round(zone["radius_km"] * km_px))
    col = zone.get("colour") or style.bloom() or style.route(ctx.theme)
    mask = Image.radial_gradient("L").resize((2 * r, 2 * r)).point(lambda v: round(max(0.0, 1.0 - v / 181.0) ** 1.5 * 0.65 * 255 * a))      # 181 is the gradient value at the edge of the disc
    disc = Image.new("RGBA", (2 * r, 2 * r), col + (0,))
    disc.putalpha(mask)
    x, y = round(xy[0]) - r, round(xy[1]) - r
    layer.alpha_composite(disc, dest=(max(x, 0), max(y, 0)), source=(max(-x, 0), max(-y, 0)))
    d = ImageDraw.Draw(layer)
    d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), outline=col + (round(170 * a),), width=max(1, round(1.5 * k)))
    if zone["label"]:
        font = ctx.fonts.load_role("sans_bold", max(12, round(14 * k)))
        draw_spaced(d, (xy[0] - measure_spaced(zone["label"].upper(), font, 0.14) / 2, xy[1] + r + max(4, round(6 * k))), zone["label"].upper(), font,
                    style.ink(ctx.theme) + (round(235 * a),), 0.14)
