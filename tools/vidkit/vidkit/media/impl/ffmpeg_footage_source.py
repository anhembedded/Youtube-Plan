"""Cuts a clip out of a video file with ffmpeg into numbered pictures, and reads them back as frames (VK-63)."""
from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
from pathlib import Path

from PIL import Image

from vidkit.core import FootageClip, FootageSource

from ..models.errors import MediaError, ToolNotFound

__all__ = ["FfmpegFootageSource", "SequenceFootageClip"]

DONE = "done.txt"


class SequenceFootageClip(FootageClip):
    """Frames kept as numbered picture files in a folder; frame `i` is the file `i` of the sorted list.

    >>> SequenceFootageClip([Path("a.jpg")], (8, 4), 30.0).frames
    1
    """

    def __init__(self, files: list[Path], size: tuple[int, int], fps: float) -> None:
        self._files, self._size, self._fps = list(files), size, fps

    @property
    def size(self) -> tuple[int, int]:
        return self._size

    @property
    def fps(self) -> float:
        return self._fps

    @property
    def frames(self) -> int:
        return len(self._files)

    def frame(self, index: int) -> Image.Image:
        path = self._files[max(0, min(len(self._files) - 1, index))]
        try:
            with Image.open(path) as im:
                return im.convert("RGB")
        except OSError as e:
            raise MediaError(f"cannot read the footage frame: {e}", file=str(path), fix="delete the footage cache folder so the clip is cut again") from e


class FfmpegFootageSource(FootageSource):
    """One ffmpeg call per clip and range: it writes `fps` pictures a second as JPEG files into a folder of `cache` named after the file and the range, so the same range
    is cut only once; the folder holds a marker file when the cut finished (a cut that was interrupted is made again).

    >>> FfmpegFootageSource(Path("cache"), ffmpeg="ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, cache: Path, ffmpeg: str = "ffmpeg") -> None:
        self._cache = Path(cache)
        self.executable = ffmpeg

    def _folder(self, path: Path, start: float, seconds: float, fps: float) -> Path:
        stat = path.stat()
        key = f"{path.resolve().as_posix()}|{stat.st_size}|{stat.st_mtime_ns}|{start:.3f}|{seconds:.3f}|{fps:g}"
        return self._cache / f"{path.stem}_{hashlib.sha1(key.encode('utf-8')).hexdigest()[:12]}"

    def open(self, path: Path, start: float, seconds: float, fps: float) -> FootageClip:
        path = Path(path)
        if not path.is_file():
            raise MediaError("footage file not found", file=str(path), fix="check the path of the clip in `clips` of scenes.json")
        if start < 0 or seconds <= 0 or fps <= 0:
            raise MediaError(f"cannot cut footage from {start:g} s for {seconds:g} s at {fps:g} frames a second", file=str(path), fix="use a start of 0 or more, a length and a frame rate above 0")
        folder = self._folder(path, start, seconds, fps)
        if not (folder / DONE).is_file():
            self._cut(path, start, seconds, fps, folder)
        files = sorted(folder.glob("*.jpg"))
        if not files:
            raise MediaError(f"the clip has no frames from {start:g} s", file=str(path), fix="start earlier: the file is shorter than that")
        with Image.open(files[0]) as first:
            size = first.size
        return SequenceFootageClip(files, size, fps)

    def _cut(self, path: Path, start: float, seconds: float, fps: float, folder: Path) -> None:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        work = folder.with_name(f"{folder.name}.cut{os.getpid()}")
        shutil.rmtree(work, ignore_errors=True)
        work.mkdir(parents=True, exist_ok=True)
        cmd = [exe, "-v", "error", "-y", "-ss", f"{start:.3f}", "-t", f"{seconds:.3f}", "-i", path.as_posix(), "-an", "-vf", f"scale=trunc(iw*sar/2)*2:ih,setsar=1,fps={fps:g}", "-q:v", "2", (work / "%05d.jpg").as_posix()]
        run = subprocess.run(cmd, capture_output=True)
        if run.returncode != 0:
            shutil.rmtree(work, ignore_errors=True)
            said = run.stderr.decode("utf-8", "replace").strip()
            if "Nothing was written" in said:
                raise MediaError(f"the clip has no frames from {start:g} s", file=str(path), fix="start earlier: the file is shorter than that")
            raise MediaError("ffmpeg could not cut the footage: " + said[-200:], file=str(path), fix="check that the file is a video ffmpeg can read")
        (work / DONE).write_text("done\n", encoding="utf-8")
        shutil.rmtree(folder, ignore_errors=True)
        os.replace(work, folder)          # the folder appears whole, so a second process never reads a half-made cut
