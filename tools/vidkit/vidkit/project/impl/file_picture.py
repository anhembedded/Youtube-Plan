"""Timeline image references and their process-local decoded picture cache (VK-164, VK-168)."""
from __future__ import annotations

from collections import OrderedDict
from pathlib import Path

from vidkit.core import Colour, Picture, PictureReference, VidkitError
from vidkit.fx import PictureTone
from vidkit.media import LocalFileFingerprintReader
from vidkit.niche import ImageSource

from ..contracts.picture_cache import PictureCache

__all__ = ["BoundedPictureCache", "FilePicture"]


def _revision(path: Path) -> tuple[int, ...]:
    try:
        info = path.stat()
    except OSError as exc:
        raise VidkitError(f"cannot read the picture: {exc}", file=str(path), fix="restore the file and run the build again") from exc
    return info.st_size, info.st_mtime_ns, info.st_ctime_ns, info.st_ino


def _check_revision(path: Path, revision: tuple[int, ...]) -> None:
    if _revision(path) != revision:
        raise VidkitError("the picture changed after the build started", file=str(path), fix="run the build again with the updated image")


class BoundedPictureCache(PictureCache):
    """Keep a working set of decoded RGBA images. Pickling transfers only the source and budget."""

    def __init__(self, source: ImageSource, max_bytes: int) -> None:
        self._source, self._max_bytes = source, max_bytes
        self._files = LocalFileFingerprintReader()
        self._pictures: OrderedDict[tuple[Path, tuple[int, ...], PictureTone | None], tuple[Picture, int]] = OrderedDict()
        self._bytes = 0

    def load(self, path: Path, revision: tuple[int, ...], tone: PictureTone | None) -> Picture:
        key = path, revision, tone
        if key in self._pictures:
            self._pictures.move_to_end(key)
            return self._pictures[key][0]
        _check_revision(path, revision)
        picture = self._source.load(path)
        _check_revision(path, revision)
        if tone is not None:
            picture = tone.apply(picture)
        w, h = picture.size
        size = w * h * 4
        # One image may exceed the budget. Keeping it alone avoids decoding it repeatedly within a frame.
        while self._pictures and self._bytes + size > self._max_bytes:
            _, (_, evicted) = self._pictures.popitem(last=False)
            self._bytes -= evicted
        self._pictures[key] = picture, size
        self._bytes += size
        return picture

    def fingerprint(self, path: Path, revision: tuple[int, ...]) -> str:
        _check_revision(path, revision)
        token = self._files.fingerprint_path(path)
        _check_revision(path, revision)
        return token

    def __reduce__(self):
        return type(self), (self._source, self._max_bytes)


class FilePicture(PictureReference):
    """File, size and tone travel with the scene. Only a process drawing the image opens its pixels."""

    def __init__(self, path: Path, size: tuple[int, int], cache: PictureCache,
                 tone: PictureTone | None = None, backdrop: Colour | None = None,
                 revision: tuple[int, ...] | None = None) -> None:
        self._path, self._size, self._cache = path, size, cache
        self._tone, self._backdrop = tone, backdrop
        self._revision = _revision(path) if revision is None else revision

    @property
    def size(self) -> tuple[int, int]:
        return self._size

    @property
    def path(self) -> str:
        return self._path.name

    def with_backdrop(self, colour: Colour) -> PictureReference:
        return FilePicture(self._path, self._size, self._cache, self._tone, colour, self._revision)

    def resolve(self) -> Picture:
        picture = self._cache.load(self._path, self._revision, self._tone)
        if picture.size != self._size:
            raise VidkitError("the decoded size differs from the measured size", file=str(self._path),
                              fix="run the build again with the updated image")
        return picture if self._backdrop is None else picture.with_backdrop(self._backdrop)

    def __scene_cache_fingerprint__(self) -> tuple:
        token = self._cache.fingerprint(self._path, self._revision)
        return self._path.as_posix(), token, self._size, self._tone, self._backdrop
