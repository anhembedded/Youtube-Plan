"""Renders a video of scenes, drawing only the scenes whose fingerprint changed and reading the rest back from a store (VK-147, D-205 section 3.1)."""
from __future__ import annotations

import hashlib
from collections.abc import Iterator

from vidkit.core import Ctx, VidkitError
from vidkit.scene import Scene, SceneError, SceneFingerprinter, SequentialScene

from ..contracts.range_frame_source import RangeFrameSource
from ..contracts.segment_store import SegmentStore
from ..contracts.stopwatch import Stopwatch
from ..models.errors import RenderError
from .frame_scene_renderer import FrameSceneRenderer

__all__ = ["CachedSceneRenderer"]


class CachedSceneRenderer(FrameSceneRenderer):
    """A scene's segment is the frames of its slot, joins into the scene included. The key of a segment is the fingerprint of the scene, of its slot length, of the join
    into it (and of the scene before it, on its own) and of `salt` (size, frame rate, quality, library versions, theme, fonts). A segment in the store is read back, any other
    is drawn by `source` and stored. With `verify` every scene is drawn and each stored segment is compared frame by frame (VK-148).

    >>> CachedSceneRenderer.__name__
    'CachedSceneRenderer'
    """

    def __init__(self, stopwatch: Stopwatch, source: RangeFrameSource, store: SegmentStore, fingerprinter: SceneFingerprinter, salt: str,
                 max_bytes: int, verify: bool = False, report_every: int = 30) -> None:
        super().__init__(stopwatch, report_every)
        self._source, self._store, self._fp, self._salt, self._max, self._verify = source, store, fingerprinter, salt, max_bytes, verify
        self.plan: list[dict] = []

    def _key(self, scene: SequentialScene, k: int) -> str:
        slot, joins = scene.slots[k], scene.joins
        comp = scene.composition
        join = (joins[k - 1], scene.easing, self._fp.fingerprint(scene.scenes[k - 1])) if k >= 1 and joins[k - 1].frames > 0 else None
        return self._fp.fingerprint((self._salt, comp.width, comp.height, comp.fps, slot.frames, scene.scenes[k], join))

    def _keys(self, scene: SequentialScene) -> list[tuple[str | None, str]]:
        """For each scene its key, or `None` and the reason when it cannot be fingerprinted."""
        out: list[tuple[str | None, str]] = []
        for k in range(len(scene.slots)):
            try:
                out.append((self._key(scene, k), ""))
            except SceneError as e:
                out.append((None, str(e)))
        return out

    @staticmethod
    def _contiguous(scene: SequentialScene) -> bool:
        at = 0
        for slot in scene.slots:
            if slot.start != at:
                return False
            at += slot.frames
        return at == scene.composition.frames

    def _raw(self, scene: Scene, ctx: Ctx) -> Iterator[bytes]:
        if not isinstance(scene, SequentialScene) or not self._contiguous(scene):
            ctx.reporter.info("scene cache: the video is not a plain run of scenes, drawing it whole")
            return self._source.raw_ranges(scene, ctx, [(0, scene.composition.frames)])
        return self._cached(scene, ctx)

    def _cached(self, scene: SequentialScene, ctx: Ctx) -> Iterator[bytes]:
        keys = self._keys(scene)
        hit = [key is not None and self._store.contains(key) for key, _ in keys]
        draw = [(s.start, s.frames) for s, h in zip(scene.slots, hit) if self._verify or not h]
        names = scene.scene_names
        self.plan = [{"scene": n, "key": key, "cached": h and not self._verify, "reason": why} for n, (key, why), h in zip(names, keys, hit)]
        ctx.reporter.info("scene cache: " + ", ".join(f"{p['scene']} {'cached' if p['cached'] else 'drawn'}" for p in self.plan))
        for p in self.plan:
            if p["key"] is None:
                ctx.reporter.info(f"scene cache: {p['scene']} is not cached: {p['reason']}")
        live = self._source.raw_ranges(scene, ctx, draw)
        try:
            for k, slot in enumerate(scene.slots):
                key = keys[k][0]
                if hit[k] and not self._verify:
                    yield from self._read_or_drop(key, names[k], scene, slot.frames)
                elif hit[k]:
                    yield from self._compare(key, names[k], scene, slot.frames, live)
                else:
                    yield from self._store_live(key, scene, slot.frames, live)
        finally:                                  # an encoder that stops early or a failed scene must not leave the store over its limit
            self._prune(ctx)

    def _prune(self, ctx: Ctx) -> None:
        if self._max >= 0:
            freed = self._store.prune(self._max)
            if freed:
                ctx.reporter.info(f"scene cache: removed {freed // 2**20} MiB of the oldest segments to stay under the limit")

    def _read_or_drop(self, key: str, name: str, scene: SequentialScene, frames: int) -> Iterator[bytes]:
        """Frames of a stored segment; one that cannot be read is deleted first, so the next build draws that scene again instead of failing for ever."""
        try:
            yield from self._store.read(key, scene.composition, frames)
        except VidkitError as exc:
            self._store.delete(key)
            raise RenderError(f"the cached segment of {name} cannot be read: {exc}", scene=name,
                              fix="the damaged segment was removed; build again to draw this scene") from exc

    def _store_live(self, key: str | None, scene: SequentialScene, frames: int, live: Iterator[bytes]) -> Iterator[bytes]:
        writer = self._store.writer(key, scene.composition) if key is not None else None
        try:
            for _ in range(frames):
                raw = next(live)
                if writer is not None:
                    writer.write(raw)
                yield raw
            if writer is not None:
                writer.commit()
        except BaseException:
            if writer is not None:
                writer.abort()
            raise

    def _compare(self, key: str, name: str, scene: SequentialScene, frames: int, live: Iterator[bytes]) -> Iterator[bytes]:
        stored_frames = None
        for i in range(frames):
            try:
                stored_frames = stored_frames or iter(self._store.read(key, scene.composition, frames))
                stored = next(stored_frames)
            except StopIteration as exc:
                self._store.delete(key)
                raise RenderError(f"the cached segment of {name} has fewer than {frames} frames", scene=name,
                                  fix="the invalid segment was removed; rebuild this scene with --scene-cache on") from exc
            except VidkitError as exc:
                self._store.delete(key)
                raise RenderError(f"the cached segment of {name} cannot be read: {exc}", scene=name,
                                  fix="the damaged segment was removed; build again to draw this scene") from exc
            raw = next(live)
            if hashlib.sha256(raw).digest() != hashlib.sha256(stored).digest():
                self._store.delete(key)
                raise RenderError(f"the cached segment of {name} differs from the drawn frame {i} of that scene", scene=name,
                                  fix="the fingerprint misses an input: report it and rebuild this scene with --scene-cache on")
            yield raw
