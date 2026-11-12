"""Compares the modification times of files."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from ..contracts.voice import Freshness
from ..models.errors import AudioError

__all__ = ["MtimeFreshness"]


class MtimeFreshness(Freshness):
    """An output is stale when an input was written after it (equal times count as fresh, so a file made in the same instant is not made again).

    >>> MtimeFreshness().is_stale(Path("/nonexistent/out.srt"), [])
    True
    """

    def is_stale(self, output: Path, inputs: Sequence[Path]) -> bool:
        for path in inputs:
            if not Path(path).is_file():
                raise AudioError("an input of the subtitles does not exist", file=str(path), fix="check the paths of the voice and the script")
        if not Path(output).is_file():
            return True
        made = Path(output).stat().st_mtime_ns
        return any(Path(p).stat().st_mtime_ns > made for p in inputs)
