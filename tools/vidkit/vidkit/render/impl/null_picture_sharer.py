"""Null picture sharer that does nothing (fallback and single-process / test use)."""
from __future__ import annotations

from contextlib import contextmanager
from typing import TYPE_CHECKING, Iterator

from ..contracts.picture_sharer import PictureSharer

if TYPE_CHECKING:
    from vidkit.core import Reporter

__all__ = ["NullPictureSharer"]


class NullPictureSharer(PictureSharer):
    """No-op picture sharer leaving standard pickle serialization untouched.

    >>> sharer = NullPictureSharer()
    >>> with sharer.sharing():
    ...     pass
    """

    @contextmanager
    def sharing(self, reporter: Reporter | None = None) -> Iterator[None]:
        yield
