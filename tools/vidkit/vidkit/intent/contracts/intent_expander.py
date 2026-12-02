"""Contract for expanding intent scenes into low-level scene specs."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.intent_models import ExpansionResult, IntentPack, IntentScene, VideoRegistry

__all__ = ["IntentExpander"]


class IntentExpander(ABC):
    """Expands an `IntentScene` using `IntentPack` and `VideoRegistry` without I/O.

    >>> IntentExpander.expand.__name__
    'expand'
    """

    @abstractmethod
    def expand(self, scene: IntentScene, pack: IntentPack, registry: VideoRegistry, file: str = "") -> ExpansionResult:
        """Expand intent shots into low-level layers, cameras, and an expansion report."""
