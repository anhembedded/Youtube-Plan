"""A linter that runs the rules it is given."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import Linter, LintRule
from ..models.finding import Finding

__all__ = ["RuleLinter"]


class RuleLinter(Linter):
    """Runs every rule in order and joins their findings.

    >>> RuleLinter(()).run.__name__
    'run'
    """

    def __init__(self, rules: tuple[LintRule, ...]) -> None:
        self._rules = tuple(rules)

    def run(self, scene: Scene) -> list[Finding]:
        return [f for rule in self._rules for f in rule.check(scene)]
