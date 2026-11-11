"""Sequential rendering of one scene."""
from __future__ import annotations

from pathlib import Path
from typing import Iterator

from vidkit.core import Ctx, Frame
from vidkit.scene import Scene

from ..contracts.encoder import Encoder
from ..contracts.scene_renderer import SceneRenderer

__all__ = ["FrameSceneRenderer"]


class FrameSceneRenderer(SceneRenderer):
    """Renders frame by frame; each frame comes from `Scene.frame` alone, so order never matters (VK-01).

    >>> sorted(FrameSceneRenderer.__abstractmethods__)
    []
    """

    def frame(self, scene: Scene, i: int, ctx: Ctx) -> Frame:
        return scene.frame(scene.composition.time_of(i), ctx)

    def _frames(self, scene: Scene, ctx: Ctx) -> Iterator[bytes]:
        for i in range(scene.composition.frames):
            yield self.frame(scene, i, ctx).convert("RGB").tobytes()

    def render(self, scene: Scene, ctx: Ctx, encoder: Encoder, audio: Path | None, out: Path) -> None:
        ctx.reporter.info(f"{scene.name}: rendering {scene.composition.frames} frames")
        encoder.encode(self._frames(scene, ctx), scene.composition, audio, out)
