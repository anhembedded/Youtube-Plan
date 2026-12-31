"""Keeps the frames of rendered scenes without loss in FFV1 files, one per scene (VK-147, VK-148, D-205 section 3.1)."""
from __future__ import annotations

import os
import shutil
import subprocess
import threading
from collections.abc import Iterator
from pathlib import Path

from vidkit.core import Composition
from vidkit.render import SegmentStore, SegmentWriter

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffmpeg_base_args

__all__ = ["Ffv1SegmentStore"]


class _Ffv1Writer(SegmentWriter):
    """Pipes raw RGB frames to ffmpeg; the file is written under a `.part` name and renamed when finished."""

    def __init__(self, command: list[str], part: Path, final: Path) -> None:
        self._part, self._final, self._errors = part, final, []
        self._proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        self._reader = threading.Thread(target=lambda: self._errors.append(self._proc.stderr.read()), daemon=True)
        self._reader.start()

    def write(self, raw: bytes) -> None:
        try:
            self._proc.stdin.write(raw)
        except (BrokenPipeError, OSError) as e:
            raise MediaError(f"ffmpeg stopped while storing a scene segment: {self._text()}", fix="free disk space under build/cache/scenes or run with --scene-cache off") from e

    def _text(self) -> str:
        self._reader.join(timeout=5)
        return b"".join(self._errors).decode(errors="replace").strip()[-300:]

    def commit(self) -> None:
        try:
            self._proc.stdin.close()
        except OSError:
            pass
        code = self._proc.wait()
        self._reader.join(timeout=5)
        self._proc.stderr.close()
        if code != 0:
            self.abort()
            raise MediaError(f"ffmpeg failed storing a scene segment (exit {code}): {self._text()}", fix="free disk space under build/cache/scenes or run with --scene-cache off")
        os.replace(self._part, self._final)

    def abort(self) -> None:
        if self._proc.poll() is None:
            self._proc.kill()
        self._proc.wait()
        try:
            self._proc.stdin.close()
        except OSError:
            pass
        self._reader.join(timeout=5)
        self._proc.stderr.close()
        self._part.unlink(missing_ok=True)


class Ffv1SegmentStore(SegmentStore):
    """A folder of `<key>.mkv` files: FFV1 keeps every RGB value exactly, so a segment read back equals the frames written.

    >>> Ffv1SegmentStore(Path("cache"), ffmpeg="ffmpeg").folder.name
    'cache'
    """

    def __init__(self, folder: Path, ffmpeg: str = "ffmpeg") -> None:
        self.folder, self._ffmpeg = Path(folder), ffmpeg

    def _exe(self) -> str:
        exe = shutil.which(self._ffmpeg)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        return exe

    def _path(self, key: str) -> Path:
        return self.folder / f"{key}.mkv"

    def contains(self, key: str) -> bool:
        return self._path(key).is_file()

    def delete(self, key: str) -> None:
        self._path(key).unlink(missing_ok=True)

    def writer(self, key: str, composition: Composition) -> SegmentWriter:
        self.folder.mkdir(parents=True, exist_ok=True)
        part = self.folder / f"{key}.{os.getpid()}.mkv.part"
        command = [*ffmpeg_base_args(self._exe(), loglevel="error"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{composition.width}x{composition.height}", "-r", str(composition.fps),
                   "-i", "-", "-c:v", "ffv1", "-level", "3", "-g", "1", "-pix_fmt", "bgr0", "-f", "matroska", str(part)]
        return _Ffv1Writer(command, part, self._path(key))

    def read(self, key: str, composition: Composition, frames: int) -> Iterator[bytes]:
        path, size = self._path(key), composition.width * composition.height * 3
        if not path.is_file():
            raise MediaError(f"scene segment {key} is not stored", fix="run the build again; it draws the scene")
        os.utime(path)                                   # the time of last use, for `prune`
        proc = subprocess.Popen([*ffmpeg_base_args(self._exe(), overwrite=False, loglevel="error"), "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        try:
            for _ in range(frames):
                raw = proc.stdout.read(size)
                while 0 < len(raw) < size:
                    more = proc.stdout.read(size - len(raw))
                    if not more:
                        break
                    raw += more
                if len(raw) != size:
                    raise MediaError(f"scene segment {key} has fewer than {frames} frames", fix=f"delete {path} and build again")
                yield raw
        finally:
            proc.kill()
            proc.wait()
            proc.stdout.close()

    def _files(self) -> list[Path]:
        return sorted(self.folder.glob("*.mkv"), key=lambda p: p.stat().st_mtime) if self.folder.is_dir() else []

    def prune(self, max_bytes: int) -> int:
        files = self._files()
        total, freed = sum(p.stat().st_size for p in files), 0
        for path in files:
            if total <= max_bytes:
                break
            size = path.stat().st_size
            path.unlink(missing_ok=True)
            total, freed = total - size, freed + size
        return freed

    def clear(self) -> int:
        freed = 0
        for path in list(self.folder.glob("*.mkv*")) if self.folder.is_dir() else []:
            freed += path.stat().st_size
            path.unlink(missing_ok=True)
        return freed
