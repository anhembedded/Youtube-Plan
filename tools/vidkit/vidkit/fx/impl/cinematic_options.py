"""Validation for optional cinematic light and particle controls."""
from __future__ import annotations

import math
from collections.abc import Mapping
from vidkit.core import VidkitError


def validate_particle_options(options: Mapping | None) -> dict | None:
    if options is None:
        return None
    if not isinstance(options, Mapping):
        raise VidkitError("particle_options must be an object")
    unknown = set(options) - {"count", "seed", "radius_px", "blur_px", "speed", "strength", "exclude"}
    if unknown:
        raise VidkitError(f"unknown particle_options keys: {sorted(unknown)}")
    try:
        count, seed = int(options.get("count", 24)), int(options.get("seed", 906))
        radius = tuple(float(x) for x in options.get("radius_px", (3, 10)))
        speed = tuple(float(x) for x in options.get("speed", (3, 5)))
        blur, strength = float(options.get("blur_px", 2)), float(options.get("strength", 0.6))
        exclusions = tuple(tuple(float(x) for x in box) for box in options.get("exclude", ()))
        valid = (0 <= count <= 300 and len(radius) == 2 and 0.1 <= radius[0] <= radius[1] <= 100
                 and len(speed) == 2 and all(math.isfinite(x) and abs(x) <= 100 for x in speed)
                 and 0 <= blur <= 32 and 0 <= strength <= 1
                 and all(len(b) == 4 and 0 <= b[0] < b[2] <= 1 and 0 <= b[1] < b[3] <= 1 for b in exclusions))
    except (TypeError, ValueError, OverflowError):
        valid = False
    if not valid:
        raise VidkitError("invalid particle_options", fix="check count, radius_px, speed, blur_px, strength and exclude")
    return {"count": count, "seed": seed, "radius": radius, "speed": speed,
            "blur": blur, "strength": strength, "exclusions": exclusions}


def validate_light_options(options: Mapping | None) -> tuple[int, float, float] | None:
    if options is None:
        return None
    if not isinstance(options, Mapping) or set(options) - {"threshold", "radius_px", "strength"}:
        raise VidkitError("invalid light_options")
    try:
        threshold = int(options.get("threshold", 200))
        radius = float(options.get("radius_px", 8))
        strength = float(options.get("strength", 0.2))
        if not (0 <= threshold <= 254 and 0 <= radius <= 32 and 0 <= strength <= 0.5):
            raise ValueError
    except (TypeError, ValueError, OverflowError) as exc:
        raise VidkitError("invalid light_options", fix="use threshold 0..254, radius_px 0..32 and strength 0..0.5") from exc
    return threshold, radius, strength

