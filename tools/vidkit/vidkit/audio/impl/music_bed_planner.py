"""Plans the level of a music bed under the voice."""
from __future__ import annotations

import math
from pathlib import Path

from vidkit.core import SoundCue

from ..contracts.voice import BedPlanner
from ..models.errors import AudioError

__all__ = ["BelowVoiceBedPlanner"]


class BelowVoiceBedPlanner(BedPlanner):
    """The bed plays from 0 s, looped to the length of the video, `below_db` under the voice: its gain is the voice's mean level minus `below_db` minus the file's own
    mean level, so the bed lands where it is meant to whatever the file's loudness. `below_db` must lie in `[lowest, highest]` (CH-11: the bed stays 26 to 30 dB
    under the narration, so the voice comes first). Both limits are the channel's and are parameters (D-076).

    >>> BelowVoiceBedPlanner().cue(Path("bed.mp3"), voice_mean_db=-19.0, file_mean_db=-17.0, below_db=28.0).gain_db
    -30.0
    """

    def __init__(self, lowest: float = 26.0, highest: float = 30.0) -> None:
        if not 0 < lowest <= highest:
            raise ValueError("a bed needs 0 < lowest <= highest dB below the voice")
        self._lowest, self._highest = lowest, highest

    def cue(self, path: Path, voice_mean_db: float, file_mean_db: float, below_db: float = 28.0) -> SoundCue:
        if not all(math.isfinite(v) for v in (voice_mean_db, file_mean_db, below_db)):
            raise AudioError("a level of the bed is not a number", file=str(path), fix="measure the voice and the bed file again")
        if not self._lowest <= below_db <= self._highest:
            raise AudioError(f"the bed would sit {below_db:g} dB under the voice, outside {self._lowest:g} to {self._highest:g} dB", file=str(path),
                             fix=f"choose a level from {self._lowest:g} to {self._highest:g} dB below the voice")
        return SoundCue(Path(path), 0.0, voice_mean_db - below_db - file_mean_db, loop=True)
