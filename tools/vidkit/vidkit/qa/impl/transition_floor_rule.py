"""VK-28: a transition does not dim the picture below a floor."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding

__all__ = ["TransitionFloorRule"]


class TransitionFloorRule(LintRule):
    """Every join of a sequence whose transition reports a darkest brightness (`min_luma`) below `floor` (0..255) is a finding; the channel keeps it above
    26 of 255 so a soft open never looks like a black frame. A hard cut (`frames` 0) has no transition to check; joins of a sequence inside a sequence are not
    visited (the outer scene reports only its own joins).

    >>> TransitionFloorRule(26).code
    'LINT-LUMA'
    """

    def __init__(self, floor: float) -> None:
        self._floor = floor

    @property
    def code(self) -> str:
        return "LINT-LUMA"

    def check(self, scene: Scene) -> list[Finding]:
        found = []
        for k, join in enumerate(scene.joins, 1):
            darkest = getattr(join.transition, "min_luma", None) if join.frames >= 1 else None      # a hard cut never runs its transition
            if darkest is not None and darkest < self._floor:
                found.append(Finding(self.code, f"join {k} dims the picture to luma {darkest:.0f}, below the floor of {self._floor:g}", scene.name, None))
        return found
