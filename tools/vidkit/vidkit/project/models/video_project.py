"""The description of one video's vidkit project."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

__all__ = ["VideoProject"]


@dataclass(frozen=True)
class VideoProject:
    """Everything one video is built from, as absolute paths and plain values: its script (with the asset register), the voice and subtitle files, the folders
    of pictures and sound effects, an optional old scene definition still being ported, and where the build goes. `register` is the file that holds the asset register when it is not the
    script (a translation shares its pictures with the original); `None` means the script. Nothing here names a niche's habits.

    >>> p = VideoProject("v", "AMN-8", "en", 1080, 1920, 30, Path("/r/vidkit"), Path("/r/s.md"), Path("/r/v.mp3"), Path("/r/s.srt"), Path("/r/img"), Path("/r/sfx"), None, Path("/r/out"))
    >>> (p.name, p.fps)
    ('v', 30)
    """
    name: str
    niche: str
    lang: str
    width: int
    height: int
    fps: int
    folder: Path
    script: Path
    voice: Path
    subtitles: Path
    images: Path
    sounds: Path
    legacy_segments: Path | None
    output: Path
    register: Path | None = None
