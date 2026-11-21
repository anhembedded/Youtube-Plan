"""Stateless view maths of MapPlate: a window that fills the frame, a descent from a wide window to a tight one, and the perspective tilt (VK-72, EPIC-018H)."""
from __future__ import annotations

import math
from vidkit.core import VidkitError

__all__ = ["descend_window", "fill_window", "perspective_coeffs", "tilt_quad", "validate_map_view"]

Window = tuple[float, float, float, float]


def validate_map_view(window: Window, border_policy: str, zoom_from: Window | None, descend_from: Window | None,
                      has_overlays: bool) -> None:
    """Reject invalid coordinate windows or unsupported border policies."""
    if border_policy not in ("none", "dashed"):
        raise VidkitError(f"invalid border_policy {border_policy!r}", fix="use 'none' or 'dashed'")
    if zoom_from is not None and descend_from is not None:
        raise VidkitError("FX-08 received two animated map windows", fix="use only descend_from for the descent or zoom_from for the theater zoom")
    if zoom_from is not None and has_overlays:
        raise VidkitError("FX-08 theater zoom cannot render tracks or zones", fix="use a negative push for a pull-out with tracks or zones")
    for bounds in (window, zoom_from, descend_from):
        if bounds is not None:
            _validate_window(bounds)


def _validate_window(window: Window) -> None:
    lon0, lon1, lat0, lat1 = window
    if lon1 <= lon0 or lat1 <= lat0:
        raise VidkitError(f"invalid map window {window}", fix="provide window as (lon0, lon1, lat0, lat1) with lon1 > lon0 and lat1 > lat0")
    if not (-89.0 <= lat0 and lat1 <= 89.0):
        raise VidkitError(f"map window {window} reaches the poles", fix="keep both latitudes between -89 and 89 degrees")


def fill_window(window: Window, size: tuple[int, int]) -> Window:
    """The window widened around its centre until a degree-true map of it has the shape of the frame, so the map covers the whole frame.

    >>> fill_window((100.0, 110.0, 10.0, 20.0), (100, 100))[2:]
    (10.0, 20.0)
    """
    lon0, lon1, lat0, lat1 = window
    cx, cy, hw, hh = (lon0 + lon1) / 2, (lat0 + lat1) / 2, (lon1 - lon0) / 2, (lat1 - lat0) / 2
    cos_c = math.cos(math.radians(cy))
    target = size[0] / size[1]
    if hw * cos_c / hh < target:
        hw = target * hh / cos_c
    else:
        hh = hw * cos_c / target
    hh = min(hh, 88.0 - abs(cy))
    return (cx - hw, cx + hw, cy - hh, cy + hh)


def _smooth(u: float) -> float:
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def descend_window(wide: Window, tight: Window, u: float) -> Window:
    """The window `u` of the way (0 to 1, eased) down from `wide` to `tight`: the centre slides, the size shrinks by a constant ratio per step, so the fall feels even.

    >>> descend_window((0.0, 40.0, 0.0, 20.0), (10.0, 20.0, 5.0, 10.0), 0.0)
    (0.0, 40.0, 0.0, 20.0)
    """
    if u <= 0.0:
        return wide
    e = _smooth(u)
    (w0, w1, s0, s1), (t0, t1, v0, v1) = wide, tight
    cx = (w0 + w1) / 2 + ((t0 + t1) / 2 - (w0 + w1) / 2) * e
    cy = (s0 + s1) / 2 + ((v0 + v1) / 2 - (s0 + s1) / 2) * e
    hw = (w1 - w0) / 2 * (((t1 - t0) / (w1 - w0)) ** e)
    hh = (s1 - s0) / 2 * (((v1 - v0) / (s1 - s0)) ** e)
    return (cx - hw, cx + hw, cy - hh, cy + hh)


def tilt_quad(size: tuple[int, int], degrees: float) -> list[tuple[float, float]]:
    """Where the corners of a `size` plate land when it leans back by `degrees`: the far (top) edge is narrower, the near edge keeps its width.

    >>> tilt_quad((100, 50), 0.0)[0]
    (0.0, 0.0)
    """
    w, h = size
    inset = w * math.sin(math.radians(degrees)) * 0.55
    return [(inset, 0.0), (w - inset, 0.0), (float(w), float(h)), (0.0, float(h))]


def perspective_coeffs(dst: list[tuple[float, float]], src: list[tuple[float, float]]) -> tuple[float, ...]:
    """The eight coefficients PIL's `Image.transform(..., PERSPECTIVE)` needs to fill the quadrilateral `dst` from the rectangle `src` (output point to source point).

    >>> perspective_coeffs([(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 0), (1, 0), (1, 1), (0, 1)])[0]
    1.0
    """
    n = 8
    mat = []
    for (x, y), (u, v) in zip(dst, src):
        mat.append([x, y, 1, 0, 0, 0, -u * x, -u * y, u])
        mat.append([0, 0, 0, x, y, 1, -v * x, -v * y, v])
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(mat[r][col]))
        mat[col], mat[piv] = mat[piv], mat[col]
        for r in range(n):
            if r != col:
                f = mat[r][col] / mat[col][col]
                mat[r] = [a - f * b for a, b in zip(mat[r], mat[col])]
    return tuple(mat[i][n] / mat[i][i] for i in range(n))
