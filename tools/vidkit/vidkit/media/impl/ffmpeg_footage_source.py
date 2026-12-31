"""Cuts a clip out of a video file with ffmpeg into numbered pictures, or reads a lossless PNG sequence bridge folder (VK-63, VK-91)."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path

from PIL import Image

from vidkit.core import FootageClip, FootageSource, VidkitError, validate_bridge_manifest

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffmpeg_base_args

__all__ = ["FfmpegFootageSource", "SequenceFootageClip"]

DONE = "done.txt"
MANIFEST = "bridge-manifest.json"


class SequenceFootageClip(FootageClip):
    """Frames kept as numbered picture files in a folder; frame `i` is file `i` of the sorted list, preserving straight RGBA when `rgba=True`.

    >>> SequenceFootageClip([Path("a.jpg")], (8, 4), 30.0).frames
    1
    """

    def __init__(self, files: list[Path], size: tuple[int, int], fps: float,
                 rgba: bool = False, layout_boxes: tuple[dict, ...] = ()) -> None:
        self._files, self._size, self._fps = list(files), size, fps
        self._rgba, self._boxes = bool(rgba), tuple(layout_boxes)

    @property
    def size(self) -> tuple[int, int]:
        return self._size

    @property
    def fps(self) -> float:
        return self._fps

    @property
    def frames(self) -> int:
        return len(self._files)

    def layout_boxes(self) -> tuple[dict, ...]:
        return self._boxes

    def frame(self, index: int) -> Image.Image:
        path = self._files[max(0, min(len(self._files) - 1, index))]
        try:
            with Image.open(path) as im:
                return im.convert("RGBA" if self._rgba else "RGB")
        except OSError as e:
            raise MediaError(f"cannot read the footage frame: {e}", file=str(path), fix="delete the footage cache folder so the clip is cut again") from e


class FfmpegFootageSource(FootageSource):
    """Opens either a PNG-sequence bridge folder (`bridge-manifest.json`) directly or cuts a video file once with ffmpeg into cached JPEG frames.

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
        if start < 0 or seconds <= 0 or fps <= 0:
            raise MediaError(f"cannot cut footage from {start:g} s for {seconds:g} s at {fps:g} frames a second", file=str(path), fix="use a start of 0 or more, a length and a frame rate above 0")
        if path.is_dir():
            return self._open_sequence_dir(path, start, seconds, fps)
        if not path.is_file():
            raise MediaError("footage file not found", file=str(path), fix="check the path of the clip in `clips` of scenes.json")
        folder = self._folder(path, start, seconds, fps)
        if not (folder / DONE).is_file():
            self._cut(path, start, seconds, fps, folder)
        files = sorted(folder.glob("*.jpg"))
        if not files:
            raise MediaError(f"the clip has no frames from {start:g} s", file=str(path), fix="start earlier: the file is shorter than that")
        with Image.open(files[0]) as first:
            size = first.size
        return SequenceFootageClip(files, size, fps)

    def _open_sequence_dir(self, folder: Path, start: float, seconds: float, fps: float) -> FootageClip:
        mpath = folder / MANIFEST
        if not mpath.is_file():
            raise MediaError("PNG sequence folder has no bridge-manifest.json", file=str(folder), fix="render the sequence through MotionRenderer so bridge-manifest.json is written")
        try:
            manifest = validate_bridge_manifest(json.loads(mpath.read_text(encoding="utf-8")), file=str(mpath))
        except (OSError, ValueError, VidkitError) as e:
            raise MediaError(f"invalid bridge-manifest.json: {e}", file=str(mpath), fix="delete the motion cache folder and re-render") from e
        mfps, total = manifest["fps"], manifest["frames"]
        if abs(mfps - fps) > 1e-3:
            raise MediaError(f"PNG sequence fps {mfps:g} does not match project fps {fps:g}", file=str(mpath), fix="render the motion sequence at the project's fps")
        all_files = [folder / f"{i:06d}.png" for i in range(total)]
        missing = next((p for p in all_files if not p.is_file()), None)
        if missing is not None:
            raise MediaError(f"missing PNG sequence frame {missing.name}", file=str(missing), fix="delete the motion cache folder so all frames are re-rendered")
        first_idx = int(round(start * fps))
        if first_idx >= total:
            raise MediaError(f"the sequence has only {total / fps:.2f} s, cannot start at {start:g} s", file=str(folder), fix="shorten `from` or lengthen the motion duration")
        end_idx = min(total, first_idx + max(1, int(round(seconds * fps))))
        return SequenceFootageClip(all_files[first_idx:end_idx], (manifest["width"], manifest["height"]), mfps,
                                   rgba=(manifest["alpha"] == "straight_rgba"), layout_boxes=tuple(manifest["layout_boxes"]))

    def _cut(self, path: Path, start: float, seconds: float, fps: float, folder: Path) -> None:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        work = folder.with_name(f"{folder.name}.cut{os.getpid()}")
        shutil.rmtree(work, ignore_errors=True)
        work.mkdir(parents=True, exist_ok=True)
        cmd = [*ffmpeg_base_args(exe, loglevel="error"), "-ss", f"{start:.3f}", "-t", f"{seconds:.3f}", "-i", path.as_posix(), "-an", "-vf", f"scale=trunc(iw*sar/2)*2:ih,setsar=1,fps={fps:g}", "-q:v", "2", (work / "%05d.jpg").as_posix()]
        run = subprocess.run(cmd, capture_output=True)
        if run.returncode != 0:
            shutil.rmtree(work, ignore_errors=True)
            said = run.stderr.decode("utf-8", "replace").strip()
            if "Nothing was written" in said:
                raise MediaError(f"the clip has no frames from {start:g} s", file=str(path), fix="start earlier: the file is shorter than that")
            raise MediaError("ffmpeg could not cut the footage: " + said[-200:], file=str(path), fix="check that the file is a video ffmpeg can read")
        (work / DONE).write_text("done\n", encoding="utf-8")
        shutil.rmtree(folder, ignore_errors=True)
        os.replace(work, folder)
