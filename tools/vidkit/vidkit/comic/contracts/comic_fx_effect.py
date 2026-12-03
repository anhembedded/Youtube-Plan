"""Abstract comic emotion & signature FX contract for `vidkit.comic` (VK-159)."""
from __future__ import annotations

from abc import abstractmethod

from vidkit.scene import Layer

from ..models import ComicMotionTag

__all__ = ["ComicFxEffect"]


class ComicFxEffect(Layer):
    """Layer that renders a comic Manpu symbol or signature FX and exposes `ComicMotionTag`.

    >>> sorted(ComicFxEffect.__abstractmethods__)
    ['comic_tag', 'draw', 'kind', 'source', 'span', 'text']
    """

    @abstractmethod
    def comic_tag(self) -> ComicMotionTag:
        """Return static `ComicMotionTag` metadata for QA rules."""
