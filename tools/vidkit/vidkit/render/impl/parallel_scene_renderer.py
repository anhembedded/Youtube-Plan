"""Rendering frames on several processes at once (VK-32): possible because a frame is a pure function of its time (VK-01)."""
from __future__ import annotations

import pickle
from collections import deque
from collections.abc import Iterator
from concurrent.futures import Future, ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from contextlib import contextmanager
from multiprocessing import shared_memory

from PIL import Image

from vidkit.core import Ctx, Picture, VidkitError, set_picture_reducer
from vidkit.scene import Scene

from ..contracts.stopwatch import Stopwatch
from ..models.errors import RenderError
from .frame_scene_renderer import FrameSceneRenderer

__all__ = ["ParallelSceneRenderer", "restore_picture"]


def restore_picture(shm_name: str, mode: str, size: tuple[int, int], backdrop: tuple[int, int, int], opaque: bool = False) -> Picture:
    """Restores a picture in a worker process from shared memory without copying the pixel buffer (EPIC-014C)."""
    shm = shared_memory.SharedMemory(name=shm_name)
    shm.buf.release()
    mm = shm._mmap
    shm._mmap = None
    img = Image.frombuffer(mode, size, mm, "raw", mode, 0, 1)
    img.readonly = 1
    arr = None
    if opaque and mode == "RGBA":
        try:
            import numpy as np
            arr = np.ndarray((size[1], size[0], 4), dtype=np.uint8, buffer=mm)
        except ImportError:
            pass
    return Picture(img, backdrop, array=arr)


@contextmanager
def _shared_pictures():
    """Places picture pixel buffers into shared memory during IPC serialization, freeing them on exit (EPIC-014C)."""
    shms: dict[int, tuple[shared_memory.SharedMemory, bool]] = {}

    def _reducer(pic: Picture):
        if id(pic) in shms:
            shm, opaque = shms[id(pic)]
            return (restore_picture, (shm.name, pic.image.mode, pic.image.size, pic.backdrop, opaque))
        try:
            opaque = pic.image.mode == "RGBA" and pic.image.getchannel("A").getextrema()[0] == 255
            raw = pic.image.tobytes()
            shm = shared_memory.SharedMemory(create=True, size=len(raw))
            shm.buf[:len(raw)] = raw
            shm.buf.release()
            del raw
            shms[id(pic)] = (shm, opaque)
            return (restore_picture, (shm.name, pic.image.mode, pic.image.size, pic.backdrop, opaque))
        except (OSError, Exception):
            return None

    set_picture_reducer(_reducer)
    try:
        yield
    finally:
        set_picture_reducer(None)
        for shm, _ in shms.values():
            try:
                shm.close()
                shm.unlink()
            except OSError:
                pass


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
        ParallelSceneRenderer._clear_caches(scene)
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
        """Clears transient per-layer render caches populated by linting so worker IPC never serializes full-frame layer bitmaps."""
        seen: set[int] = set()
        stack: list[object] = [scene]
        while stack:
            obj = stack.pop()
            if id(obj) in seen or isinstance(obj, Picture):
                continue
            seen.add(id(obj))
            d = getattr(obj, "__dict__", None)
            if d is not None:
                for name in ("_cache", "_work"):
                    if isinstance(d.get(name), dict):
                        d[name].clear()
                stack.extend(v for k, v in d.items() if k not in ("_cache", "_work"))
            elif isinstance(obj, (tuple, list)):
                stack.extend(obj)
        import gc
        gc.collect()

    @staticmethod
    def _sendable(scene: Scene, ctx: Ctx) -> None:
        try:
            pickle.dumps((scene, ctx))
        except (pickle.PicklingError, AttributeError, TypeError) as e:
            raise RenderError(f"the scene cannot be sent to worker processes: {e}", scene=scene.name,
                              fix="render with one worker, or replace the closure or lambda in a layer with a class") from e

    def _raw(self, scene: Scene, ctx: Ctx) -> Iterator[bytes]:
        total = scene.composition.frames
        pending: deque[tuple[Future, int, int]] = deque()
        self._clear_caches(scene)
        with _shared_pictures():
            self._sendable(scene, ctx)
            with ProcessPoolExecutor(self._workers, initializer=_start, initargs=(scene, ctx)) as pool:
                try:
                    for first in range(0, total, self._chunk):
                        count = min(self._chunk, total - first)
                        pending.append((pool.submit(_chunk, first, count), first, count))
                        while len(pending) >= 2 * self._workers:
                            yield from self._result(scene, *pending.popleft())
                    while pending:
                        yield from self._result(scene, *pending.popleft())
                finally:
                    for future, _, _ in pending:
                        future.cancel()
