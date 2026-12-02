"""Renders a scene as RGBA frames and reads how much of it is transparent (VK-140)."""
from __future__ import annotations

from collections.abc import Iterator

from vidkit.core import Ctx
from vidkit.scene import Scene

from .frame_scene_renderer import FrameSceneRenderer

__all__ = ["AlphaSceneRenderer"]


class AlphaSceneRenderer(FrameSceneRenderer):
    """Like `FrameSceneRenderer`, but each frame keeps its alpha channel. After a render, `transparent_share` is the share of pixels with alpha 0 over all frames
    and `first_alpha_min` the lowest alpha of the first frame, so a check needs no eyes.

    >>> from vidkit.render import MonotonicStopwatch
    >>> AlphaSceneRenderer(MonotonicStopwatch()).transparent_share
    0.0
    """

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.transparent_share, self.first_alpha_min = 0.0, 255

    def _raw(self, scene: Scene, ctx: Ctx) -> Iterator[bytes]:
        clear, total, n = 0, 0, 0
        for frame in self.frames(scene, ctx, 0, scene.composition.frames):
            rgba = frame.convert("RGBA")
            alpha = rgba.getchannel("A")
            if n == 0:
                self.first_alpha_min = alpha.getextrema()[0]
            hist = alpha.histogram()
            clear, total, n = clear + hist[0], total + sum(hist), n + 1
            self.transparent_share = clear / total
            yield rgba.tobytes()
