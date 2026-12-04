"""Port: the keys one layer of an effect may have (VK-98), injected by `project` because the catalogue lives there."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

__all__ = ["KeyCatalogue"]


class KeyCatalogue(ABC):
    """Names the keys of a layer that its effect does not know.

    >>> KeyCatalogue.unknown.__name__
    'unknown'
    """

    @abstractmethod
    def unknown(self, fx: str, layer: Mapping) -> tuple[str, ...]:
        """The keys of `layer` that the effect `fx` has no place for; `()` when all are known or the effect is not in the catalogue."""
