"""The abstract scene renderer."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from pathlib import Path

from vidkit.core import Ctx, Frame
from vidkit.scene import Scene

from .encoder import Encoder

__all__ = ["SceneRenderer"]


class SceneRenderer(ABC):
    """Renders single frames, a run of frames or a whole scene.

    >>> sorted(SceneRenderer.__abstractmethods__)
    ['frame', 'frames', 'render']
    """

    @abstractmethod
    def frame(self, scene: Scene, i: int, ctx: Ctx) -> Frame:
        """Frame `i` rendered alone, equal to the same frame in a full render (VK-01, VK-02); `ValueError` unless `0 <= i < composition.frames`."""

    @abstractmethod
    def frames(self, scene: Scene, ctx: Ctx, first: int, count: int) -> Iterator[Frame]:
        """`count` frames from frame `first` (a second or two of the video, VK-02); `ValueError` when the run leaves the scene."""

    @abstractmethod
    def render(self, scene: Scene, ctx: Ctx, encoder: Encoder, audio: Path | None, out: Path) -> None:
        """Render every frame of the scene through `encoder` into `out`, reporting progress and the time per frame through `ctx.reporter` (VK-32)."""
