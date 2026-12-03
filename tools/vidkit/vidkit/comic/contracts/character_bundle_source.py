"""Abstract Character Bundle source port for `vidkit.comic` (VK-160)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models import CharacterBundle

__all__ = ["CharacterBundleSource"]


class CharacterBundleSource(ABC):
    """Loads per-character data & presets from an external store without embedding niche data in `comic`.

    >>> sorted(CharacterBundleSource.__abstractmethods__)
    ['list_ids', 'load']
    """

    @abstractmethod
    def load(self, character_id: str) -> CharacterBundle:
        """Load the `CharacterBundle` for `character_id`, or raise `ComicError` if missing/invalid."""

    @abstractmethod
    def list_ids(self) -> tuple[str, ...]:
        """Return sorted available `character_id` names."""
