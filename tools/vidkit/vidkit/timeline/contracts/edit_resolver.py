"""Port: the seconds of every clip (VK-163)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from ..models import EditTimeline, PlacedClip

__all__ = ["EditResolver"]


class EditResolver(ABC):
    """Turns numbers and references into seconds.

    >>> EditResolver.resolve.__name__
    'resolve'
    """

    @abstractmethod
    def resolve(self, spec: EditTimeline, lengths: Mapping[str, float]) -> tuple[PlacedClip, ...]:
        """One `PlacedClip` per clip in track order; `lengths` is the measured seconds of each audio clip by id (`TL-05` for an unknown id or a cycle)."""
