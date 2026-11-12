"""A layer whose metadata cannot be trusted is a warning (scene design 5.6)."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["UnknownLayerRule"]


class UnknownLayerRule(LintRule):
    """Each layer with `known` False (a wrapped old function) is a warning: the other rules cannot see inside it.

    >>> UnknownLayerRule().code
    'LINT-UNKNOWN'
    """

    @property
    def code(self) -> str:
        return "LINT-UNKNOWN"

    def check(self, scene: Scene) -> list[Finding]:
        return [Finding(self.code, "a layer hides its content from lint (legacy function)", i.scene, i.start, severity="warning")
                for i in items(scene) if not i.layer.known]
