"""Contract for the table of particle presets (VK-133)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.particle_preset import ParticlePreset

__all__ = ["ParticlePresetBook"]


class ParticlePresetBook(ABC):
    """Looks a preset up by name.

    >>> ParticlePresetBook.get.__name__
    'get'
    """

    @abstractmethod
    def get(self, name: str, pointer: str = "") -> ParticlePreset:
        """The preset called `name`; an unknown name raises a `VidkitError` with `pointer` and the known names."""

    @abstractmethod
    def names(self) -> tuple[str, ...]:
        """Every preset name."""
