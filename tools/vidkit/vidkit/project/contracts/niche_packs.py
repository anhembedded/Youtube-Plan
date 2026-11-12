"""The abstract loader of niche packs (VK-36)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.niche_pack import NichePack

__all__ = ["NichePackLoader"]


class NichePackLoader(ABC):
    """Finds the pack of a niche by its name.

    >>> sorted(NichePackLoader.__abstractmethods__)
    ['load']
    """

    @abstractmethod
    def load(self, niche: str) -> NichePack:
        """The pack of `niche`; `VidkitError` naming the file and the key when there is none, when it cannot be read or when it holds a key nobody reads (a typo
        must not silently leave a rule off)."""
