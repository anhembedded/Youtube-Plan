"""Rendering frames on several processes at once (VK-32): possible because a frame is a pure function of its time (VK-01)."""
from __future__ import annotations

import dataclasses
import multiprocessing
import pickle
from collections import deque
from collections.abc import Iterator, Sequence
from concurrent.futures import Future, ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool

from vidkit.core import Ctx, NullReporter, VidkitError
from vidkit.scene import Scene

from ..contracts.picture_sharer import PictureSharer
from ..contracts.stopwatch import Stopwatch
from ..models.errors import RenderError
from .frame_scene_renderer import FrameSceneRenderer
from .shared_memory_picture_sharer import SharedMemoryPictureSharer, restore_picture

__all__ = ["ParallelSceneRenderer", "restore_picture"]


def _start(scene: Scene, ctx: Ctx) -> None:
    """Runs once in each worker process: keeps the scene and context on `_chunk` (a function attribute), so they travel once per worker and not once
    per chunk. This state lives in the worker process only and no caller can see it; it is the one place a process pool needs state that outlives a call."""
    try:
        import cv2
        cv2.setNumThreads(1)
    except ImportError:
        pass
    _chunk.scene, _chunk.ctx = scene, ctx


def _chunk(first: int, count: int) -> list[bytes]:
    scene, ctx = _chunk.scene, _chunk.ctx
    if first // 300 != getattr(_chunk, "epoch", -1):
        _chunk.epoch = first // 300
        scene.clear_cache()
    return [scene.frame(scene.composition.time_of(i), ctx).convert("RGB").tobytes() for i in range(first, first + count)]


class ParallelSceneRenderer(FrameSceneRenderer):
    """Same frames as `FrameSceneRenderer`, produced by `workers` processes in chunks of `chunk` frames and handed on in order. At most `2 x workers`
    chunks are in flight, so memory stays bounded however long the video is.

    The scene and the context must be picklable (a closure or a lambda inside a layer is not): that is reported as a `RenderError`. The workers start with `spawn`, never `fork`: a process that has
    used threads (OpenCV, a thread pool) and then forks can leave its children stuck for ever (TASK-024; the test suite and a build hung on Linux with OpenCV installed).

    >>> from vidkit.render import MonotonicStopwatch
    >>> ParallelSceneRenderer(MonotonicStopwatch(), workers=2).frame.__name__
    'frame'
    """

    def __init__(self, stopwatch: Stopwatch, workers: int, chunk: int = 8, report_every: int = 30, sharer: PictureSharer | None = None) -> None:
        super().__init__(stopwatch, report_every)
        if workers < 1 or chunk < 1:
            raise ValueError("workers and chunk must be at least 1")
        self._workers, self._chunk = workers, chunk
        self._sharer = sharer if sharer is not None else SharedMemoryPictureSharer()

    @staticmethod
    def _result(scene: Scene, future: Future, first: int, count: int) -> list[bytes]:
        """The chunk's frames, or a RenderError that names the scene and the frames (a VidkitError of the scene's own layers is passed on as it is)."""
        try:
            return future.result()
        except VidkitError:
            raise
        except BrokenProcessPool as e:
            raise RenderError(f"a worker process died while rendering frames {first}..{first + count - 1}", scene=scene.name,
                              fix="render with fewer workers (memory may have run out) or with one worker to see the cause") from e
        except Exception as e:
            raise RenderError(f"rendering frames {first}..{first + count - 1} failed: {type(e).__name__}: {e}", scene=scene.name,
                              fix="render with one worker to see the full error") from e

    @staticmethod
    def _clear_caches(scene: Scene) -> None:
        """Clears transient per-layer render caches via contract so worker IPC never serializes full-frame layer bitmaps (PRB-5, EPIC-016F)."""
        scene.clear_cache()
        import gc
        gc.collect()

    def _chunks(self, ranges: Sequence[tuple[int, int]]) -> Iterator[tuple[int, int]]:
        """Each run cut into chunks of at most `chunk` frames, run after run."""
        for first, count in ranges:
            for at in range(first, first + count, self._chunk):
                yield at, min(self._chunk, first + count - at)

    @staticmethod
    def _sendable(scene: Scene, ctx: Ctx) -> None:
        try:
            pickle.dumps((scene, ctx))
        except (pickle.PicklingError, AttributeError, TypeError) as e:
            raise RenderError(f"the scene cannot be sent to worker processes: {e}", scene=scene.name,
                              fix="render with one worker, or replace the closure or lambda in a layer with a class") from e

    def raw_ranges(self, scene: Scene, ctx: Ctx, ranges: Sequence[tuple[int, int]]) -> Iterator[bytes]:
        total = scene.composition.frames
        for first, count in ranges:
            if first < 0 or count < 0 or first + count > total:
                raise ValueError(f"frames {first}..{first + count - 1} are outside the scene ({total} frames)")
        pending: deque[tuple[Future, int, int]] = deque()
        self._clear_caches(scene)
        reporter = getattr(ctx, "reporter", None)
        worker_ctx = dataclasses.replace(ctx, reporter=NullReporter()) if reporter is not None else ctx
        with self._sharer.sharing(reporter):
            self._sendable(scene, worker_ctx)
            with ProcessPoolExecutor(self._workers, mp_context=multiprocessing.get_context("spawn"), initializer=_start, initargs=(scene, worker_ctx)) as pool:
                try:
                    for first, count in self._chunks(ranges):
                        pending.append((pool.submit(_chunk, first, count), first, count))
                        while len(pending) >= 2 * self._workers:
                            yield from self._result(scene, *pending.popleft())
                    while pending:
                        yield from self._result(scene, *pending.popleft())
                finally:
                    for future, _, _ in pending:
                        future.cancel()
