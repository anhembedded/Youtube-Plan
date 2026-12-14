"""The description of one video project (a numbered build of one video in one language)."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

__all__ = ["VideoProject"]


@dataclass(frozen=True)
class VideoProject:
    """`id` is its permanent number (`VP-001`), also the start of its folder name. Everything the video is built from, as absolute paths and plain values: its script (with the asset register), the voice and subtitle files, the folders
    of pictures and sound effects, an optional old scene definition still being ported, and where the build goes. `register` is the file that holds the asset register when it is not the
    script (a translation shares its pictures with the original); `None` means the script. `scenes` is the scene file when it is not `scenes.json` beside `project.json`
    (the two languages of a video share one timeline, VK-38); `None` means that file. `timeline` true means `script` is a `timeline.json`, built by the timeline path (D-211): `voice` and `subtitles` then name the files the build writes under `build/`, and `register` is required. `speech` false means nobody speaks: no subtitle track and no burned words (D-186). `music` is the file of the music bed under the voice, when the video has one (VK-57); `music_dir` is the folder of the music files a scene may name (`BGM-nn_*.mp3`, VK-64). Nothing here names a niche's habits.

    >>> p = VideoProject("VP-001", "v", "AMN-8", "en", 1080, 1920, 30, Path("/r/vidkit"), Path("/r/s.md"), Path("/r/v.mp3"), Path("/r/s.srt"), Path("/r/img"), Path("/r/sfx"), None, Path("/r/out"))
    >>> (p.id, p.name, p.fps)
    ('VP-001', 'v', 30)
    """
    id: str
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
    scenes: Path | None = None
    music: Path | None = None
    music_dir: Path | None = None
    speech: bool = True
    timeline: bool = False
