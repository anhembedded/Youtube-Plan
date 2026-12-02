"""Contract for making a small, quick-to-seek copy of a footage file (VK-140)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["ProxyMaker"]


class ProxyMaker(ABC):
    """Makes the proxy of a footage file: the same picture at a lower height with every frame a key frame, so the editor can jump anywhere fast.

    >>> ProxyMaker.make.__name__
    'make'
    """

    @abstractmethod
    def make(self, source: Path, out: Path, height: int) -> bool:
        """Write the proxy of `source` to `out`, `height` pixels high; return `False` and leave `out` alone when it is already newer than `source`."""
