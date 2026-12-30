"""Lint rule `LINT-MASK-EMPTY`: flags MaskedLayer whose target subject was missing (VK-115)."""
from __future__ import annotations

from vidkit.scene import MaskedLayer, Scene

from ..contracts.checks import LintRule
from ..impl.timeline import items
from ..models.finding import Finding

__all__ = ["MaskSubjectRule"]


class MaskSubjectRule(LintRule):
    """Reports `LINT-MASK-EMPTY` when a `MaskedLayer` references an unknown subject.

    >>> MaskSubjectRule().code
    'LINT-MASK-EMPTY'
    """

    @property
    def code(self) -> str:
        return "LINT-MASK-EMPTY"

    def check(self, scene: Scene) -> list[Finding]:
        out: list[Finding] = []
        for item in items(scene):
            missing = getattr(item.layer, "missing_subject", None)
            if isinstance(item.layer, MaskedLayer) and missing:
                out.append(Finding(
                    self.code,
                    f"mask subject {missing!r} not found in picture subjects",
                    item.scene or scene.name,
                    round(item.start, 2),
                    severity="error",
                    fix=f"declare {missing!r} under `subjects`",
                ))
        return out
