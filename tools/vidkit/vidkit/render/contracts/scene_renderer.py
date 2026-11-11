"""The abstract scene renderer."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import Ctx, Frame
from vidkit.scene import Scene

from .encoder import Encoder

__all__ = ["SceneRenderer"]


class SceneRenderer(ABC):
    """Renders single frames or a whole scene.

    >>> sorted(SceneRenderer.__abstractmethods__)
    ['frame', 'render']
    """

    @abstractmethod
    def frame(self, scene: Scene, i: int, ctx: Ctx) -> Frame:
        """Frame `i` rendered alone (VK-02)."""

    @abstractmethod
    def render(self, scene: Scene, ctx: Ctx, encoder: Encoder, audio: Path | None, out: Path) -> None:
        """Render every frame of the scene through `encoder` into `out`."""
