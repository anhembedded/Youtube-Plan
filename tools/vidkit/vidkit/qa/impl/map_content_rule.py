"""VK-28: flag empty map plates, including stills without orientation content."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["MapContentRule"]


class MapContentRule(LintRule):
    """Reports long empty map plates without map content, orientation labels or explanatory cards.

    >>> MapContentRule().code
    'LINT-MAP-EMPTY'
    """

    def __init__(self, min_seconds: float = 3.0) -> None:
        self._min_seconds = min_seconds

    @property
    def code(self) -> str:
        return "LINT-MAP-EMPTY"

    def check(self, scene: Scene) -> list[Finding]:
        every = items(scene)
        found = []
        for item in every:
            fx_id = getattr(item.layer, "fx_id", None)
            if fx_id != "FX-08":
                clip = getattr(item.layer, "_clip", None)
                boxes = clip.layout_boxes() if clip is not None and hasattr(clip, "layout_boxes") else ()
                if not boxes:
                    continue
                dur = item.end - item.start
                if dur <= self._min_seconds:
                    continue
                if any(b.get("role") in ("title", "label", "legend") for b in boxes):
                    continue
                found.append(Finding(self.code, f"motion clip ({dur:.1f} s) exports layout boxes without orientation content", item.scene, item.start))
                continue
            dur = item.end - item.start
            if dur <= self._min_seconds:
                continue
            has_route = bool(getattr(item.layer, "_route", ()))
            has_tracks = bool(getattr(item.layer, "_tracks", ()))
            has_zones = bool(getattr(item.layer, "_zones", ()))
            has_motion = bool(getattr(item.layer, "_descend_from", None) or getattr(item.layer, "_zoom_from", None))
            has_orientation = bool(getattr(item.layer, "_title", "") and (
                getattr(item.layer, "_subtitle", "") or
                any(place["name"].strip() for place in getattr(item.layer, "_places", ()))
            ))
            has_cards = any(
                o.scene == item.scene
                and getattr(o.layer, "fx_id", None) in ("FX-07", "FX-19", "FX-20", "FX-03", "FX-05")
                and o.start < item.end and o.end > item.start
                for o in every
            )
            if not (has_route or has_tracks or has_zones or has_motion or has_orientation or has_cards):
                found.append(Finding(
                    self.code,
                    f"map plate ({dur:.1f} s) has no routes, tracks, zones, motion, titled orientation, or text cards",
                    item.scene,
                    item.start
                ))
        return found
