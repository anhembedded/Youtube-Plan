"""A segment store that keeps frames in memory (a fake of the `SegmentStore` port, VK-147)."""
from __future__ import annotations

from vidkit.render import SegmentStore, SegmentWriter


class _MemoryWriter(SegmentWriter):
    def __init__(self, store, key):
        self._store, self._key, self._frames = store, key, []

    def write(self, raw):
        self._frames.append(raw)

    def commit(self):
        self._store.segments[self._key] = self._frames

    def abort(self):
        self._frames = []


class MemorySegmentStore(SegmentStore):
    def __init__(self):
        self.segments, self.reads, self.pruned = {}, [], []

    def contains(self, key):
        return key in self.segments

    def delete(self, key):
        self.segments.pop(key, None)

    def writer(self, key, composition):
        return _MemoryWriter(self, key)

    def read(self, key, composition, frames):
        self.reads.append(key)
        return iter(self.segments[key][:frames])

    def prune(self, max_bytes):
        self.pruned.append(max_bytes)
        return 0

    def clear(self):
        self.segments.clear()
        return 0
