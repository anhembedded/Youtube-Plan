"""The abstract source of raw frames for runs of frame numbers."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator, Sequence

from vidkit.core import Ctx
from vidkit.scene import Scene

__all__ = ["RangeFrameSource"]


class RangeFrameSource(ABC):
    """Draws only the frames asked for, in the order asked (the cache of rendered scenes draws just the scenes that changed, VK-147).

    >>> sorted(RangeFrameSource.__abstractmethods__)
    ['raw_ranges']
    """

    @abstractmethod
    def raw_ranges(self, scene: Scene, ctx: Ctx, ranges: Sequence[tuple[int, int]]) -> Iterator[bytes]:
        """RGB bytes of the frames of every `(first, count)` run in `ranges`, run after run; `ValueError` when a run leaves the scene."""
