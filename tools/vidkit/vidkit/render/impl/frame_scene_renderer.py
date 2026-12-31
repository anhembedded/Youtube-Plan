"""Sequential rendering of one scene."""
from __future__ import annotations

import gc
from collections.abc import Iterator, Sequence
from pathlib import Path

from vidkit.core import Ctx, Frame
from vidkit.scene import Scene

from ..contracts.encoder import Encoder
from ..contracts.range_frame_source import RangeFrameSource
from ..contracts.scene_renderer import SceneRenderer
from ..contracts.stopwatch import Stopwatch

__all__ = ["FrameSceneRenderer"]

ETA_AFTER = 0.05  # share of the frames drawn before the progress line gives the time left (owner, D-195): earlier the rate still carries the start-up


class FrameSceneRenderer(SceneRenderer, RangeFrameSource):
    """Renders frame by frame; each frame comes from `Scene.frame` alone, so order never matters (VK-01). A progress line is sent every
    `report_every` frames with the rate, and, once `ETA_AFTER` of the frames are drawn, the seconds left at that rate (D-195); a last line gives the time
    per frame (VK-32).

    >>> from vidkit.render import MonotonicStopwatch
    >>> FrameSceneRenderer(MonotonicStopwatch()).frame.__name__
    'frame'
    """

    def __init__(self, stopwatch: Stopwatch, report_every: int = 30) -> None:
        if report_every < 1:
            raise ValueError("report_every must be at least 1")
        self._watch, self._every = stopwatch, report_every

    def _check(self, scene: Scene, first: int, count: int) -> None:
        n = scene.composition.frames
        if first < 0 or count < 0 or first + count > n:
            raise ValueError(f"frames {first}..{first + count - 1} are outside the scene ({n} frames)")

    def frame(self, scene: Scene, i: int, ctx: Ctx) -> Frame:
        self._check(scene, i, 1)
        return scene.frame(scene.composition.time_of(i), ctx)

    def frames(self, scene: Scene, ctx: Ctx, first: int, count: int) -> Iterator[Frame]:
        self._check(scene, first, count)                 # at the call, not at the first frame
        return (scene.frame(scene.composition.time_of(i), ctx) for i in range(first, first + count))

    def raw_ranges(self, scene: Scene, ctx: Ctx, ranges: Sequence[tuple[int, int]]) -> Iterator[bytes]:
        for first, count in ranges:
            for frame in self.frames(scene, ctx, first, count):
                yield frame.convert("RGB").tobytes()

    def _raw(self, scene: Scene, ctx: Ctx) -> Iterator[bytes]:
        """RGB bytes of every frame in order."""
        return self.raw_ranges(scene, ctx, [(0, scene.composition.frames)])

    def _reported(self, scene: Scene, ctx: Ctx) -> Iterator[bytes]:
        total, start = scene.composition.frames, self._watch.seconds()
        first = None                                     # when the first frame came out: the time left is measured from it, so worker start-up does not count
        release = getattr(scene, "release_before", None)
        for done, raw in enumerate(self._raw(scene, ctx), 1):
            yield raw
            if release is not None and done % self._every == 0:
                release(done)
                gc.collect()
            if first is None:
                first = self._watch.seconds()
            if done % self._every == 0 and done < total:
                now = self._watch.seconds()
                rate = done / max(now - start, 1e-9)
                pace = (done - 1) / max(now - first, 1e-9)
                left = f", about {(total - done) / pace:.0f} s left" if done >= total * ETA_AFTER else ""
                ctx.reporter.progress(scene.name, done, total, f"{rate:.1f} frames/s{left}")
        elapsed = self._watch.seconds() - start
        ctx.reporter.progress(scene.name, total, total, f"{elapsed:.1f} s")
        ctx.reporter.info(f"{scene.name}: {total} frames in {elapsed:.1f} s, {elapsed / total * 1000:.0f} ms per frame")

    def render(self, scene: Scene, ctx: Ctx, encoder: Encoder, audio: Path | None, out: Path) -> None:
        ctx.reporter.info(f"{scene.name}: rendering {scene.composition.frames} frames")
        try:
            encoder.encode(self._reported(scene, ctx), scene.composition, audio, out)
        finally:
            scene.clear_cache()
            gc.collect()
