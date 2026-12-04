"""Port: from a resolved timeline to plain scene data (VK-166)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from ..models import CompiledEdit, EditDefaults, EditTimeline, PlacedClip

__all__ = ["EditCompiler"]


class EditCompiler(ABC):
    """Compiles down to the scene model that exists, so drawing, lint and mix are reused.

    >>> EditCompiler.compile.__name__
    'compile'
    """

    @abstractmethod
    def compile(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], picture_sizes: Mapping[str, tuple[int, int]],
                frame_size: tuple[int, int], defaults: EditDefaults) -> CompiledEdit:
        """The scenes, sounds and subtitle lines; `picture_sizes` are the pixels of each picture after its tone, `frame_size` the video frame."""
