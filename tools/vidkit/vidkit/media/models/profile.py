"""How hard the encoder works: a quality level (VK-32)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["EncodeProfile"]


@dataclass(frozen=True)
class EncodeProfile:
    """`crf` (lower is better), the top bit rate in kbit/s (the channel keeps clips under 50 MiB with it, D-028), the x264 `preset`, the H.264 `level`,
    the audio bit rate in kbit/s and the distance between key frames in seconds (the old `-g 60` at 30 fps is 2 s). Nothing here is fixed by the tool (D-076).

    The numbers are those of the old `render_lib.QUALITY` (sample: crf 23, 1700 kbit/s; final: crf 18, 3200 kbit/s).

    >>> (EncodeProfile.sample().crf, EncodeProfile.final().maxrate_kbps)
    (23, 3200)
    """
    name: str
    crf: int
    maxrate_kbps: int
    preset: str
    level: str = "4.1"
    audio_kbps: int = 128
    keyframe_seconds: float = 2.0

    def __post_init__(self) -> None:
        if not 0 <= self.crf <= 51 or self.maxrate_kbps < 1 or self.audio_kbps < 1 or self.keyframe_seconds <= 0:
            raise ValueError("a profile needs crf 0..51, bit rates of at least 1 kbit/s and a key frame distance above 0 s")

    @classmethod
    def preview(cls) -> "EncodeProfile":
        """The quick look at 480p and 10 fps (owner, 2026-11-29, VK-94): the fastest to encode."""
        return cls("preview", 28, 900, "veryfast")

    @classmethod
    def sample(cls) -> "EncodeProfile":
        """The fast draft for checking a cut."""
        return cls("sample", 23, 1700, "medium")

    @classmethod
    def final(cls) -> "EncodeProfile":
        """The delivery quality."""
        return cls("final", 18, 3200, "slow")
