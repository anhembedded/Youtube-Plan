"""Contract for dynamic audio ducking (VK-121, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["AudioDucker"]


class AudioDucker(ABC):
    """Ducks `music` under `voice` using sidechain compression.

    >>> AudioDucker.duck.__name__
    'duck'
    """

    @abstractmethod
    def duck(self, voice: Path, music: Path, out: Path,
             threshold_db: float = -24.0, ratio: float = 4.0,
             attack_ms: float = 20.0, release_ms: float = 250.0) -> None:
        """Mix `voice` and ducked `music` into `out`."""
