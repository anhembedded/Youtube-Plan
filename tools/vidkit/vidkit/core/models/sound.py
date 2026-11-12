"""A sound placed on a timeline."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

__all__ = ["Loudness", "SoundCue"]


@dataclass(frozen=True)
class SoundCue:
    """A sound file that starts `start` seconds into the video, `gain_db` louder (negative: quieter) than the file itself; with `loop` it repeats until the track ends
    (a music bed shorter than the video); `clip` is the `(from, to)` seconds of the file that play (the rest is cut away) and `speed` the playing speed
    from 0.5 to 2.0 (VK-25).

    >>> SoundCue(Path("whoosh.mp3"), 1.5, -19.0).start
    1.5
    """
    path: Path
    start: float
    gain_db: float = 0.0
    loop: bool = False
    clip: tuple[float, float] | None = None
    speed: float = 1.0

    def __post_init__(self) -> None:
        if self.start < 0:
            raise ValueError("a sound cannot start before the video does")
        if not 0.5 <= self.speed <= 2.0:
            raise ValueError("a sound plays at a speed from 0.5 to 2.0")
        if self.clip is not None and not 0 <= self.clip[0] < self.clip[1]:
            raise ValueError("a clip needs 0 <= from < to")


@dataclass(frozen=True)
class Loudness:
    """The level a finished track is set to: integrated loudness in LUFS and the highest true peak in dBTP. Both belong to the channel or the platform, not to the tool (D-076).

    >>> Loudness(-14.0, -1.5).true_peak_db
    -1.5
    """
    lufs: float
    true_peak_db: float = -1.5

    def __post_init__(self) -> None:
        if not -70 <= self.lufs <= 0 or self.true_peak_db > 0:
            raise ValueError("loudness needs a target between -70 and 0 LUFS and a true peak at or below 0 dBTP")
