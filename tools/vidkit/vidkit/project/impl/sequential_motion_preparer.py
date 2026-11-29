"""One motion render at a time, before the frame workers start, so at most one headless browser runs (VK-95)."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import FootageClip, Reporter
from vidkit.render import Stopwatch

from ..contracts.motion_preparer import MotionPreparer

__all__ = ["SequentialMotionPreparer"]


class SequentialMotionPreparer(MotionPreparer):
    """Calls `FootageClip.prepare` in layer order and reports each sequence; the cache is trimmed once, at the end, with the folders of this build pinned.

    >>> from vidkit.render import MonotonicStopwatch
    >>> SequentialMotionPreparer(None, MonotonicStopwatch()).prepare(object(), 0)
    0
    """

    def __init__(self, reporter: Reporter, stopwatch: Stopwatch) -> None:
        self._reporter, self._watch = reporter, stopwatch

    @staticmethod
    def _clips(scene, windows) -> list[tuple[str, FootageClip]]:
        fps, found = scene.composition.fps, []
        for placed in scene.placed_layers():
            clips = placed.layer.footage_clips()
            if not clips:
                continue
            start, end = (placed.offset / fps + t for t in placed.layer.span)
            if windows is None or any(start < b and end > a for a, b in windows):
                found.extend((placed.scene_name, clip) for clip in clips)
        return found

    def prepare(self, built, max_bytes: int | None, windows: tuple[tuple[float, float], ...] | None = None) -> int:
        cache = getattr(built, "motion_cache", None)
        if cache is None:
            return 0
        wanted = self._clips(built.scene, windows)
        pinned: set[Path] = set()
        for number, (scene_name, clip) in enumerate(wanted, 1):
            started = self._watch.seconds()
            folder = clip.prepare()
            if folder is not None:
                pinned.add(Path(folder))
                self._reporter.info(f"motion {number}/{len(wanted)} {scene_name}: {Path(folder).name} in {self._watch.seconds() - started:.1f} s")
        if pinned and max_bytes is not None:
            removed = cache.prune(max_bytes=max_bytes, pinned=pinned)
            if removed:
                self._reporter.info(f"motion cache: removed {removed} old sequence(s) to stay within {max_bytes / 2**30:.1f} GiB")
        return len(pinned)
