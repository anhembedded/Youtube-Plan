"""Validation for optional cinematic camera, light and particle controls."""
from __future__ import annotations

import difflib
import math
from collections.abc import Mapping
from vidkit.core import VidkitError

__all__ = ["validate_camera_options", "validate_light_options", "validate_particle_options"]

_CAMERA_KEYS = ("move", "zoom_from", "zoom_to", "pan_x", "pan_y", "easing", "continuity")
_PARTICLE_KEYS = ("count", "seed", "radius_px", "blur_px", "speed", "strength", "exclude")
_LIGHT_KEYS = ("threshold", "radius_px", "strength")


def _reject_unknown_keys(label: str, options: Mapping, allowed: tuple[str, ...]) -> None:
    unknown = sorted(set(options) - set(allowed))
    if not unknown:
        return
    hints = []
    for key in unknown:
        if label == "camera" and key == "ease":
            hints.append("use 'easing' (smooth/linear/through) instead of 'ease'")
        else:
            matches = difflib.get_close_matches(key, allowed, n=1, cutoff=0.55)
            if matches:
                hints.append(f"did you mean '{matches[0]}' for '{key}'?")
    fix = "; ".join(hints) if hints else f"allowed keys: {', '.join(allowed)}"
    raise VidkitError(f"unknown {label} keys: {unknown}", fix=fix)


def validate_camera_options(options: Mapping | None) -> Mapping:
    """Validate `cinematic-fullbleed` `camera` keys so typos like `easng` or `ease` fail loudly."""
    if options is None:
        return {}
    if not isinstance(options, Mapping):
        raise VidkitError("cinematic camera must be an object")
    _reject_unknown_keys("camera", options, _CAMERA_KEYS)
    return options


def validate_particle_options(options: Mapping | None) -> dict | None:
    if options is None:
        return None
    if not isinstance(options, Mapping):
        raise VidkitError("particle_options must be an object")
    _reject_unknown_keys("particle_options", options, _PARTICLE_KEYS)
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
    if not isinstance(options, Mapping):
        raise VidkitError("invalid light_options")
    _reject_unknown_keys("light_options", options, _LIGHT_KEYS)
    try:
        threshold = int(options.get("threshold", 200))
        radius = float(options.get("radius_px", 8))
        strength = float(options.get("strength", 0.2))
        if not (0 <= threshold <= 254 and 0 <= radius <= 32 and 0 <= strength <= 0.5):
            raise ValueError
    except (TypeError, ValueError, OverflowError) as exc:
        raise VidkitError("invalid light_options", fix="use threshold 0..254, radius_px 0..32 and strength 0..0.5") from exc
    return threshold, radius, strength

