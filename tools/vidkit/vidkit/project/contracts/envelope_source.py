"""Contract for the loudness a layer may react to (VK-139)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.audio import EnvelopeSamples

__all__ = ["EnvelopeSource"]


class EnvelopeSource(ABC):
    """Gives the loudness of one sound when a layer asks for it.

    >>> EnvelopeSource.get.__name__
    'get'
    """

    @abstractmethod
    def get(self) -> EnvelopeSamples:
        """The loudness of the sound; read at most once per build."""
