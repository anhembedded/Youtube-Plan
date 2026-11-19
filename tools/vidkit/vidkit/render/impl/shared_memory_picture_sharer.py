"""Shared memory picture sharer across worker processes (PRB-5, D-134)."""
from __future__ import annotations

import copyreg
from contextlib import contextmanager
from multiprocessing import shared_memory
from typing import TYPE_CHECKING, Iterator

from PIL import Image

from vidkit.core import Picture

from ..contracts.picture_sharer import PictureSharer

if TYPE_CHECKING:
    from vidkit.core import Reporter

__all__ = ["SharedMemoryPictureSharer", "restore_picture"]


def restore_picture(shm_name: str, mode: str, size: tuple[int, int], backdrop: tuple[int, int, int], opaque: bool = False) -> Picture:
    """Restores a picture in a worker process from shared memory without piping pixel bytes through IPC (EPIC-014C, EPIC-016F).

    >>> from multiprocessing import shared_memory
    >>> shm = shared_memory.SharedMemory(create=True, size=16)
    >>> try:
    ...     shm.buf[:] = b'\\x00' * 16
    ...     pic = restore_picture(shm.name, 'RGBA', (2, 2), (0, 0, 0))
    ...     pic.backdrop
    ... finally:
    ...     shm.close()
    ...     shm.unlink()
    (0, 0, 0)
    """
    shm = shared_memory.SharedMemory(name=shm_name)
    try:
        raw_bytes = bytes(shm.buf)
    finally:
        shm.close()

    img = Image.frombuffer(mode, size, raw_bytes, "raw", mode, 0, 1)
    img.readonly = 1
    arr = None
    if opaque and mode == "RGBA":
        try:
            import numpy as np
            arr = np.frombuffer(raw_bytes, dtype=np.uint8, count=size[0] * size[1] * 4).reshape((size[1], size[0], 4))
        except ImportError:
            pass
    return Picture(img, backdrop, array=arr)


def _register_reducer(reducer):
    old = copyreg.dispatch_table.get(Picture)
    copyreg.dispatch_table[Picture] = reducer
    return old


def _restore_dispatch(old_dispatch, shms):
    if old_dispatch is not None:
        copyreg.dispatch_table[Picture] = old_dispatch
    else:
        copyreg.dispatch_table.pop(Picture, None)
    for shm, _ in shms.values():
        try:
            shm.close()
            shm.unlink()
        except OSError:
            pass


class SharedMemoryPictureSharer(PictureSharer):
    """Places picture pixel buffers into shared memory during IPC serialization, freeing them on exit.

    >>> sharer = SharedMemoryPictureSharer()
    >>> with sharer.sharing():
    ...     pass
    """

    @contextmanager
    def sharing(self, reporter: Reporter | None = None) -> Iterator[None]:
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
                shms[id(pic)] = (shm, opaque)
                return (restore_picture, (shm.name, pic.image.mode, pic.image.size, pic.backdrop, opaque))
            except Exception as e:
                if reporter is not None:
                    reporter.warn(f"shared memory picture allocation failed, falling back to copy: {e}")
                return (Picture, (pic.image, pic.backdrop, pic.array))

        old_dispatch = _register_reducer(_reducer)
        try:
            yield
        finally:
            _restore_dispatch(old_dispatch, shms)
