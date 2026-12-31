"""Takes single frames out of a video file with ffmpeg."""
from __future__ import annotations

import io
import os
import shutil
import subprocess
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from PIL import Image

from vidkit.qa import FrameGrabber

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffmpeg_base_args

__all__ = ["FfmpegFrameGrabber"]


class FfmpegFrameGrabber(FrameGrabber):
    """One ffmpeg call per frame, the picture read from the pipe as PNG (no temporary file); a second past the end of the picture gives `None`.

    >>> FfmpegFrameGrabber(ffmpeg="ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg", workers: int | None = None, reporter=None) -> None:
        self.executable = ffmpeg
        self.workers = workers if workers is not None else max(2, min(8, (os.cpu_count() or 2) // 2))   # ffmpeg runs at once; each is short and decodes with threads too
        self.reporter = reporter

    def grab_many(self, path: Path, seconds: Sequence[float], width: int) -> list[Image.Image | None]:
        """The frames of `grab`, taken by up to `workers` ffmpeg runs at the same time (EPIC-014B): each run decodes only from the keyframe before its second, so a
        single run over the whole file (tried, same pixels) is slower than many short ones; the order of `seconds` is kept and the first failure is raised.
        """
        if len(seconds) < 2:
            return super().grab_many(path, seconds, width)
        total = len(seconds)
        results: list[Image.Image | None] = [None] * total
        done = 0
        with ThreadPoolExecutor(max_workers=min(self.workers, total)) as pool:
            futures = {pool.submit(self.grab, path, s, width): i for i, s in enumerate(seconds)}
            for fut in as_completed(futures):
                results[futures[fut]] = fut.result()
                done += 1
                if self.reporter and total >= 10 and (done % 20 == 0 or done == total):
                    self.reporter.info(f"extracted {done}/{total} review frames ({done * 100 // total}%)")
        return results

    def grab(self, path: Path, second: float, width: int) -> Image.Image | None:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        cmd = [*ffmpeg_base_args(exe, overwrite=False, loglevel="error"), "-ss", f"{second:.3f}", "-i", Path(path).as_posix(), "-frames:v", "1", "-vf", f"scale={width}:-2", "-f", "image2pipe", "-vcodec", "png", "-"]
        run = subprocess.run(cmd, capture_output=True)
        if run.returncode != 0:
            raise MediaError(f"ffmpeg could not take the frame at {second:g} s: " + run.stderr.decode("utf-8", "replace").strip()[-200:], file=str(path), fix="check that the file is a video")
        if not run.stdout:
            return None
        return Image.open(io.BytesIO(run.stdout)).convert("RGB")
