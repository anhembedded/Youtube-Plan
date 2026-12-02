"""Contract for turning an easing name into a curve (VK-130, D-199 section 3.3)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .easing import Easing

__all__ = ["EasingResolver"]


class EasingResolver(ABC):
    """Looks up a curve by name (`"out_cubic"`, `"in_out_back"`, `"bezier(0.2,0,0,1)"`, a name from the pack) and raises `VidkitError` with a fix for an unknown one.

    >>> sorted(EasingResolver.__abstractmethods__)
    ['names', 'resolve']
    """

    @abstractmethod
    def resolve(self, name: str, pointer: str = "") -> Easing:
        """The curve called `name`; `pointer` says where the name was written, for the error."""

    @abstractmethod
    def names(self) -> tuple[str, ...]:
        """Every plain name the resolver knows (not the `bezier(...)` form)."""
