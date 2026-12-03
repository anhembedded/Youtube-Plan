"""Lazy FootageClip backed by MotionCache: zero render during static lint, single-still render for `video-frame`, full sequence for video builds (VK-91)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

from vidkit.core import FootageClip, MotionCache

from ..models.errors import MediaError
from .ffmpeg_footage_source import SequenceFootageClip

__all__ = ["LazyMotionFootageClip"]


class LazyMotionFootageClip(FootageClip):
    """Defers PNG rendering until `frame(index)` is drawn, exposing deterministic size, fps, frame count and `layout_boxes` immediately for static QA lint (VK-91).

    >>> LazyMotionFootageClip(None, {"width": 16, "height": 12, "fps": 10.0, "frames": 5, "alpha": "opaque", "layout_boxes": ()}, 0, 5).size
    (16, 12)
    """

    def __init__(self, cache: MotionCache | None, request: dict, first_idx: int, count: int) -> None:
        self._cache = cache
        self._request = dict(request)
        self._first = max(0, int(first_idx))
        self._count = max(1, int(count))
        self._size = (int(request["width"]), int(request["height"]))
        self._fps = float(request["fps"])
        self._rgba = str(request.get("alpha", "opaque")) == "straight_rgba"
        self._boxes = tuple(request.get("layout_boxes", ()))
        self._resolved: SequenceFootageClip | None = None
        self.still_only = False

    @property
    def size(self) -> tuple[int, int]:
        return self._size

    @property
    def fps(self) -> float:
        return self._fps

    @property
    def frames(self) -> int:
        return self._count

    def layout_boxes(self) -> tuple[dict, ...]:
        return self._boxes

    def __scene_cache_fingerprint__(self) -> dict:
        # The cache's LRU metadata changes on every hit; only request inputs and
        # the resolved frame paths/content belong in the scene key.
        return {"request": self._request, "first": self._first, "count": self._count,
                "size": self._size, "fps": self._fps, "rgba": self._rgba,
                "boxes": self._boxes, "resolved": self._resolved, "still_only": self.still_only}

    def _load_png(self, path: Path) -> Image.Image:
        try:
            with Image.open(path) as im:
                return im.convert("RGBA" if self._rgba else "RGB")
        except OSError as e:
            raise MediaError(f"cannot read rendered motion frame: {e}", file=str(path), fix="delete the motion_cache folder and re-render") from e

    def prepare(self) -> Path:
        """Render the whole sequence now (or find it in the cache) and keep its frame list, so no frame draw starts the renderer later (VK-95)."""
        if self._cache is None:
            raise MediaError("LazyMotionFootageClip has no MotionCache", fix="wire ContentAddressedMotionCache")
        folder = self._cache.resolve_sequence(self._request)
        files = [folder / f"{i:06d}.png" for i in range(self._first, self._first + self._count)]
        self._resolved = SequenceFootageClip(files, self._size, self._fps, rgba=self._rgba, layout_boxes=self._boxes)
        return folder

    def frame(self, index: int) -> Image.Image:
        if self._cache is None:
            raise MediaError("LazyMotionFootageClip has no MotionCache", fix="wire ContentAddressedMotionCache")
        clamped = max(0, min(self._count - 1, index))
        abs_idx = self._first + clamped
        if self.still_only and self._resolved is None:
            return self._load_png(self._cache.resolve_still(self._request, frame=abs_idx))
        if self._resolved is None:
            self.prepare()
        return self._resolved.frame(clamped)
