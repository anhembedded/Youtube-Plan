"""The abstract effect: anything in the kit's catalog of visual effects has an ID and a title."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["Effect"]


class Effect(ABC):
    """A catalogued effect. `fx_id` is its permanent ID (`FX-01`, never reused or renumbered) and `title` a short English name; both are listed in the
    effect index (`tools/vidkit/docs/fx/README.md`), and a test fails when a class and the index disagree.

    >>> sorted(Effect.__abstractmethods__)
    ['fx_id', 'title']
    """

    @property
    @abstractmethod
    def fx_id(self) -> str:
        """`FX-` and at least two digits."""

    @property
    @abstractmethod
    def title(self) -> str:
        """A short English name, such as `Micro push`."""
