"""The abstract check of a map against a niche's policy (VK-17)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from vidkit.qa import Finding

__all__ = ["MapChecker"]


class MapChecker(ABC):
    """Checks what a map shows against what its niche forbids.

    >>> sorted(MapChecker.__abstractmethods__)
    ['check']
    """

    @abstractmethod
    def check(self, config: Mapping, scene: str | None = None, lang: str | None = None) -> list[Finding]:
        """One finding per forbidden layer in `config["layers"]` and per forbidden name in `config["names"]`; none when the policy forbids nothing. A layer the policy allows for `lang` is not reported."""
