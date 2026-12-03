"""Abstract comic speech and SFX layer contract for `vidkit.comic` (VK-158)."""
from __future__ import annotations

from abc import abstractmethod

from vidkit.scene import Layer

from ..models import ComicMotionTag

__all__ = ["ComicSpeechRenderer"]


class ComicSpeechRenderer(Layer):
    """Layer that renders a comic speech bubble or stylized SFX text and exposes `ComicMotionTag`.

    >>> sorted(ComicSpeechRenderer.__abstractmethods__)
    ['comic_tag', 'draw', 'kind', 'source', 'span', 'text']
    """

    @abstractmethod
    def comic_tag(self) -> ComicMotionTag:
        """Return static `ComicMotionTag` metadata for QA rules."""
