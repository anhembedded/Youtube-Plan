"""Port: the rules `TL-01..TL-14` of section 4.3 of the design (VK-165, built in EPIC-041D)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from ..models import EditDefaults, EditIssue, EditTimeline, PlacedClip

__all__ = ["EditChecker"]


class EditChecker(ABC):
    """Finds every broken rule of a resolved timeline.

    >>> EditChecker.check.__name__
    'check'
    """

    @abstractmethod
    def check(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float],
              picture_sizes: Mapping[str, tuple[int, int]], defaults: EditDefaults) -> tuple[EditIssue, ...]:
        """Every issue, each with its `pointer` and `fix`; none of the rules is switched on or off by a niche."""
