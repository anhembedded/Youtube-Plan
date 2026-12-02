"""What `video-sound` says about the sound of one scene (D-191 3.5, VK-110)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["SceneSound"]


@dataclass(frozen=True)
class SceneSound:
    """The sound of one scene: its loudness and sample peak in the full mix, the mean volume of the voice and of the music (`None` when silent or absent), their difference, the silences of the mix inside the scene
    and the cues heard in it (`file`, `kind`, `start`, `end`, `gain_db`).

    >>> SceneSound("SC-1", 0.0, 8.0, -14.0, -1.5, -22.0, -50.0, 28.0, (), ()).to_dict()["voice_over_music_db"]
    28.0
    """
    scene: str
    start: float
    end: float
    lufs: float | None
    peak_dbfs: float | None
    voice_mean_db: float | None
    music_mean_db: float | None
    voice_over_music_db: float | None
    silences: tuple[tuple[float, float], ...]
    cues: tuple[dict, ...]

    def to_dict(self) -> dict[str, object]:
        """The JSON form of D-191 3.5."""
        return {"scene": self.scene, "start": self.start, "end": self.end, "lufs": self.lufs, "peak_dbfs": self.peak_dbfs, "voice_mean_db": self.voice_mean_db, "music_mean_db": self.music_mean_db,
                "voice_over_music_db": self.voice_over_music_db, "silences": [list(s) for s in self.silences], "cues": list(self.cues)}
