"""Rendering frames on several processes at once (VK-32): possible because a frame is a pure function of its time (VK-01)."""
from __future__ import annotations

import pickle
from collections import deque
from collections.abc import Iterator
from concurrent.futures import Future, ProcessPoolExecutor

from vidkit.core import Ctx
from vidkit.scene import Scene

from ..contracts.stopwatch import Stopwatch
from ..models.errors import RenderError
from .frame_scene_renderer import FrameSceneRenderer

__all__ = ["ParallelSceneRenderer"]


def _start(scene: Scene, ctx: Ctx) -> None:
    """Runs once in each worker process: keeps the scene and context on `_chunk` (a function attribute), so they travel once per worker and not once
    per chunk. This state lives in the worker process only and no caller can see it; it is the one place a process pool needs state that outlives a call."""
    _chunk.scene, _chunk.ctx = scene, ctx


def _chunk(first: int, count: int) -> list[bytes]:
    scene, ctx = _chunk.scene, _chunk.ctx
    return [scene.frame(scene.composition.time_of(i), ctx).convert("RGB").tobytes() for i in range(first, first + count)]


class ParallelSceneRenderer(FrameSceneRenderer):
    """Same frames as `FrameSceneRenderer`, produced by `workers` processes in chunks of `chunk` frames and handed on in order. At most `2 x workers`
    chunks are in flight, so memory stays bounded however long the video is.

    The scene and the context must be picklable (a closure or a lambda inside a layer is not): that is reported as a `RenderError`.

    >>> from vidkit.render import MonotonicStopwatch
    >>> ParallelSceneRenderer(MonotonicStopwatch(), workers=2).frame.__name__
    'frame'
    """

    def __init__(self, stopwatch: Stopwatch, workers: int, chunk: int = 8, report_every: int = 30) -> None:
        super().__init__(stopwatch, report_every)
        if workers < 1 or chunk < 1:
            raise ValueError("workers and chunk must be at least 1")
        self._workers, self._chunk = workers, chunk

    @staticmethod
    def _sendable(scene: Scene, ctx: Ctx) -> None:
        try:
            pickle.dumps((scene, ctx))
        except (pickle.PicklingError, AttributeError, TypeError) as e:
            raise RenderError(f"the scene cannot be sent to worker processes: {e}", scene=scene.name,
                              fix="render with one worker, or replace the closure or lambda in a layer with a class") from e

    def _raw(self, scene: Scene, ctx: Ctx) -> Iterator[bytes]:
        self._sendable(scene, ctx)
        total = scene.composition.frames
        spans = [(first, min(self._chunk, total - first)) for first in range(0, total, self._chunk)]
        pending: deque[Future] = deque()
        with ProcessPoolExecutor(self._workers, initializer=_start, initargs=(scene, ctx)) as pool:
            try:
                for first, count in spans:
                    pending.append(pool.submit(_chunk, first, count))
                    while len(pending) >= 2 * self._workers:
                        yield from pending.popleft().result()
                while pending:
                    yield from pending.popleft().result()
            finally:
                for future in pending:
                    future.cancel()
