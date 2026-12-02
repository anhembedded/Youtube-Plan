"""Default numerical motion analyzer reading `Layer.motion_samples` (VK-125)."""
from __future__ import annotations

import math

from vidkit.core import Ctx
from vidkit.scene import Scene

from ..contracts.motion_analyzer import MotionAnalyzer
from ..impl.timeline import items

__all__ = ["DefaultMotionAnalyzer"]


class DefaultMotionAnalyzer(MotionAnalyzer):
    """Summarizes `max_speed_px_s`, `still_seconds`, `pan_px`, and `blur_active` per scene.

    >>> DefaultMotionAnalyzer.analyze.__name__
    'analyze'
    """

    def analyze(self, scene: Scene, ctx: Ctx, step_s: float = 0.25) -> list[dict[str, object]]:
        step = max(0.05, step_s)
        by_scene: dict[str, dict[str, object]] = {}
        for item in items(scene):
            sname = item.scene or scene.name
            rec = by_scene.setdefault(sname, {"name": sname, "max_speed_px_s": 0.0, "still_seconds": 0.0, "pan_px": 0.0, "blur_active": False})
            dur = max(0.0, item.end - item.start)
            n = max(2, int(dur / step) + 1)
            times = tuple(round(item.start + i * dur / max(1, n - 1), 4) for i in range(n))
            samples = item.layer.motion_samples(times, ctx)
            if not samples:
                if not item.layer.moving:
                    rec["still_seconds"] = round(float(rec["still_seconds"]) + dur, 2)
                continue
            prev = None
            for t, x, y, spd, blur in samples:
                rec["max_speed_px_s"] = max(float(rec["max_speed_px_s"]), float(spd))
                rec["blur_active"] = bool(rec["blur_active"] or blur)
                if prev is not None:
                    rec["pan_px"] = round(float(rec["pan_px"]) + math.hypot(x - prev[0], y - prev[1]), 2)
                    if spd < 1.0:
                        rec["still_seconds"] = round(float(rec["still_seconds"]) + step, 2)
                prev = (x, y)
        return list(by_scene.values())
