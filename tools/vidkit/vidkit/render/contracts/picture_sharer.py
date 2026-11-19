"""Contract for sharing pictures across worker processes during parallel render (PRB-5, D-134)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, ContextManager

if TYPE_CHECKING:
    from vidkit.core import Reporter

__all__ = ["PictureSharer"]


class PictureSharer(ABC):
    """Manages process serialization and shared memory lifecycle for Picture objects.

    >>> from vidkit.render import NullPictureSharer
    >>> isinstance(NullPictureSharer(), PictureSharer)
    True
    """

    @abstractmethod
    def sharing(self, reporter: Reporter | None = None) -> ContextManager[None]:
        """Context manager active during scene dispatch to worker processes."""
        raise NotImplementedError
