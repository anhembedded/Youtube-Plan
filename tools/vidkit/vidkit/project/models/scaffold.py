"""The request to create a new video project."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

__all__ = ["ScaffoldRequest"]


@dataclass(frozen=True)
class ScaffoldRequest:
    """What `video-new` is asked to make: the video folder, the language, the frame, and where the inputs are (paths from the video folder; `None` takes the convention of
    the language). `scenes_from` is the project folder whose `scenes.json` this project shares (a second language of the same video); `None` makes a scene file of its own.

    >>> ScaffoldRequest(Path("v"), "en", "N", 1080, 1920, 30).scenes_from is None
    True
    """
    video: Path
    lang: str
    niche: str
    width: int
    height: int
    fps: int
    script: str | None = None
    voice: str | None = None
    subtitles: str | None = None
    images: str = "images"
    sounds: str = "repo:Docs/Resources/Audio/SFX"
    scenes_from: Path | None = None
