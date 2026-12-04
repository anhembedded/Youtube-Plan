"""Port: the voice track of a timeline, made of one file per spoken line (VK-167, D-212)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

__all__ = ["VoiceJoiner"]


class VoiceJoiner(ABC):
    """Lays the line files on one track at their seconds.

    >>> sorted(VoiceJoiner.__abstractmethods__)
    ['join']
    """

    @abstractmethod
    def join(self, lines: Sequence[tuple[Path, float, float, float]], seconds: float, out: Path) -> Path:
        """Write `out`, a track exactly `seconds` long with each `(file, start, seconds, gain_db)` line at its `start` (a line is cut to its `seconds`, never changed in level
        beyond `gain_db`, never normalised) and silence elsewhere; when `out` was made from the same lines before, it is kept and not made again. `VidkitError` when a file is missing."""
