"""VK-15: nothing stands still for too long (a switchable rule, D-076)."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["StillnessRule"]

TOLERANCE = 1e-6          # seconds: a gap of exactly the limit is not a finding, whatever the float rounding of frame times


class StillnessRule(LintRule):
    """Reports every stretch of the video longer than `max_seconds` in which no layer that declares motion is shown. Layers whose metadata cannot be trusted
    (`known` False) count as moving here and are reported by `UnknownLayerRule` instead. Nothing is reported after `ignore_from` seconds (an end card
    that is meant to stand still).

    >>> StillnessRule(2.5).code
    'LINT-STILL'
    """

    def __init__(self, max_seconds: float, ignore_from: float | None = None) -> None:
        if max_seconds <= 0:
            raise ValueError("max_seconds must be above 0")
        self._max, self._ignore = max_seconds, ignore_from

    @property
    def code(self) -> str:
        return "LINT-STILL"

    def check(self, scene: Scene) -> list[Finding]:
        total = scene.composition.frames / scene.composition.fps
        spans = sorted((min(i.start, total), min(i.end, total), i.scene) for i in items(scene) if (not i.layer.known or i.layer.moving) and i.end > i.start)
        found, cursor = [], 0.0
        for start, end, _ in [*spans, (total, total, "")]:
            if start - cursor > self._max + TOLERANCE:
                found.extend(self._gap(scene, cursor, min(start, self._ignore) if self._ignore is not None else start))
            cursor = max(cursor, end)
        return found

    def _gap(self, scene: Scene, a: float, b: float) -> list[Finding]:
        if b - a <= self._max + TOLERANCE:
            return []
        holder = next((i.scene for i in items(scene) if i.start <= a < i.end), scene.name)
        return [Finding(self.code, f"nothing moves from {a:.1f} s to {b:.1f} s ({b - a:.1f} s, the limit is {self._max:g} s)", holder, a)]
