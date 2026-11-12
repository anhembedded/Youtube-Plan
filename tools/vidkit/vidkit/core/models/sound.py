"""A sound placed on a timeline."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

__all__ = ["SoundCue"]


@dataclass(frozen=True)
class SoundCue:
    """A sound file that starts `start` seconds into the video, `gain_db` louder (negative: quieter) than the file itself.

    >>> SoundCue(Path("whoosh.mp3"), 1.5, -19.0).start
    1.5
    """
    path: Path
    start: float
    gain_db: float = 0.0

    def __post_init__(self) -> None:
        if self.start < 0:
            raise ValueError("a sound cannot start before the video does")
