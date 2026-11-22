"""VK-84: archival footage clips must keep the niche's required fit mode (e.g. 'contain', uncropped)."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["FootageFitRule"]


class FootageFitRule(LintRule):
    """Reports FX-17 footage layers whose `fit` differs from `required_fit` (for example `'contain'` so 4:3 archival clips are never cropped).

    >>> FootageFitRule("contain").code
    'LINT-FOOTAGE-FIT'
    """

    def __init__(self, required_fit: str = "contain") -> None:
        self._fit = required_fit

    @property
    def code(self) -> str:
        return "LINT-FOOTAGE-FIT"

    def check(self, scene: Scene) -> list[Finding]:
        found = []
        for item in items(scene):
            if getattr(item.layer, "fx_id", None) != "FX-17":
                continue
            fit = getattr(item.layer, "fit", None)
            if fit != self._fit:
                found.append(Finding(
                    self.code,
                    f"FX-17 clip uses fit={fit!r}, niche policy requires {self._fit!r}",
                    item.scene,
                    item.start,
                    severity="warning",
                ))
        return found
