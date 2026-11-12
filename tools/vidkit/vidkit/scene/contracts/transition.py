"""The abstract transition between two frames (VK-11)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Frame

__all__ = ["Transition"]


class Transition(ABC):
    """Mixes two opaque frames of one size by an amount `u` between 0 and 1.

    >>> sorted(Transition.__abstractmethods__)
    ['blend']
    """

    @abstractmethod
    def blend(self, a: Frame, b: Frame, u: float) -> Frame:
        """`a` at `u = 0`, `b` at `u = 1`; an opaque frame of the same size; `ValueError` when the sizes differ. The caller keeps `u` in 0..1."""

    @property
    def min_luma(self) -> float | None:
        """The darkest brightness (0..255) the transition lets the picture reach, or None when it never goes below its inputs (a lint rule reads this)."""
        return None
