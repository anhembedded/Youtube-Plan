"""Camera units (VK-150): convert pixel cameras to picture ratios with a round-trip proof, and report files that mix both."""
from __future__ import annotations

from typing import Callable

from ..models.scene_model import Diagnostic

__all__ = ["convert_cameras", "mixed_camera_units", "picture_size_after_crop"]

SizeOf = Callable[[str], "tuple[int, int] | None"]
TOLERANCE_PX = 1e-6


def picture_size_after_crop(size: tuple[int, int], tone: object) -> tuple[int, int]:
    """Size of a picture once `picture_tones.crop` is applied (rounded as `ChartTone` rounds), the size ratios are taken against.

    >>> picture_size_after_crop((2000, 1000), {"crop": [0, 0, 0.5, 1]})
    (1000, 1000)
    """
    crop = tone.get("crop") if isinstance(tone, dict) else None
    if not crop:
        return size
    w, h = size
    return round(crop[2] * w) - round(crop[0] * w), round(crop[3] * h) - round(crop[1] * h)


def _cameras(scenes: list) -> list[tuple[str, str, dict]]:
    return [(str(s.get("name", i)), k, c) for i, s in enumerate(scenes) if isinstance(s, dict) and isinstance(s.get("cameras"), dict)
            for k, c in s["cameras"].items() if isinstance(c, dict)]


def mixed_camera_units(scenes: list, file: str) -> list[Diagnostic]:
    """One warning when cameras of a scene file use both pixels and ratios.

    >>> mixed_camera_units([{"cameras": {"a": {"units": "ratio"}, "b": {}}}], "f")[0].severity
    'warning'
    """
    first_px = None
    used = set()
    for scene, name, c in _cameras(scenes):
        unit = c.get("units", "px")
        if isinstance(unit, str):                       # a wrong type is the reader's own `units` error
            used.add(unit)
            first_px = first_px or ((scene, name) if unit == "px" else None)
    if used >= {"px", "ratio"} and first_px:
        return [Diagnostic("warning", file, first_px[0], None, "units", f"cameras mix pixel and ratio units (camera {first_px[1]!r} is in pixels)",
                           "write every camera with `units: ratio` (`video-scenes-units <folder> --write` converts the plain `cameras` of a file; a `shots` camera needs `units: ratio` and a `frame` or `keys`)")]
    return []


def convert_cameras(scenes: list, size_of: SizeOf) -> tuple[int, list[str], float]:
    """Rewrite pixel cameras as ratios in place; `(converted, reasons kept, largest round-trip error in px)`.

    >>> s = [{"name": "A", "cameras": {"c": {"picture": "V", "keys": [{"t": 0, "x": 50, "y": 25, "w": 100}]}}}]
    >>> convert_cameras(s, lambda v: (200, 100))[0], s[0]["cameras"]["c"]["keys"][0]["x"]
    (1, 0.25)
    """
    done, kept, worst = 0, [], 0.0
    for scene, name, cam in _cameras(scenes):
        if cam.get("units", "px") != "px":
            continue
        size = size_of(cam["picture"]) if isinstance(cam.get("picture"), str) else None
        if size is None:
            kept.append(f"{scene}/{name}: picture {cam.get('picture')!r} not found")
        elif cam.get("ease") == "curve":
            kept.append(f"{scene}/{name}: ease curve is not allowed with ratio units yet")
        elif not (isinstance(cam.get("keys"), list) and cam["keys"] and all(isinstance(k, dict) and all(isinstance(k.get(a), (int, float)) and not isinstance(k.get(a), bool) for a in "xyw") for k in cam["keys"])):
            kept.append(f"{scene}/{name}: keys are not plain x, y, w numbers")
        else:
            iw, ih = size
            new = [{**k, "x": k["x"] / iw, "y": k["y"] / ih, "w": k["w"] / iw} for k in cam["keys"]]
            err = max((abs(n["x"] * iw - k["x"]) + abs(n["y"] * ih - k["y"]) + abs(n["w"] * iw - k["w"]) for n, k in zip(new, cam["keys"])), default=0.0)
            if not err <= TOLERANCE_PX or not all(0 < n["w"] <= 4 for n in new):      # `not <=` also refuses NaN and infinity
                kept.append(f"{scene}/{name}: converted values do not round-trip or leave the 0 to 4 width limit")
                continue
            worst, cam["keys"], cam["units"] = max(worst, err), new, "ratio"
            done += 1
    return done, kept, worst
