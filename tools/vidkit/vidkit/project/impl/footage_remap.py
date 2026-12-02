"""Reads `freeze`, `reverse` and `time_map` of a footage entry into a time remapper (VK-134)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import FreezeRemap, PointRemap, ReverseRemap, TimeMapPoint, TimeRemapper

__all__ = ["remapper_of"]


def remapper_of(extra: dict, length: float, speed: float, scene: str) -> TimeRemapper | None:
    """The time map an FX-17 entry asks for, or `None` when it only plays at `speed`; asking for more than one is an error that says which to keep.

    >>> remapper_of({"freeze": 1.0}, 4.0, 1.0, "SC-1").describe()
    'freeze at 1s, speed 1'
    """
    asked = [k for k in ("time_map", "freeze", "reverse") if k in extra and extra[k] is not None and extra[k] is not False]
    if len(asked) > 1:
        raise VidkitError(f"the FX-17 entry sets {' and '.join(asked)} together", scene=scene, fix="keep only one of `time_map`, `freeze` and `reverse`")
    if "time_map" in asked:
        raw = extra["time_map"]
        if not isinstance(raw, list) or not all(isinstance(p, (list, tuple)) and len(p) == 2 for p in raw):
            raise VidkitError("`time_map` is not a list of [layer seconds, clip seconds] pairs", scene=scene, fix="write `time_map: [[0, 0], [2, 1.5]]`")
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for p in raw for v in p):
            raise VidkitError("`time_map` has a pair that is not two numbers", scene=scene, fix="write numbers only: `time_map: [[0, 0], [2, 1.5]]`")
        return PointRemap([TimeMapPoint(float(a), float(b)) for a, b in raw])
    if "freeze" in asked:
        return FreezeRemap(float(extra["freeze"]), speed)
    return ReverseRemap(length, speed) if "reverse" in asked else None
