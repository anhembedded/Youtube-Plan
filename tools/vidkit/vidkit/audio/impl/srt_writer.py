"""Writes SRT subtitle files."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from ..contracts.speech import SubtitleWriter
from ..models.cue import Cue
from ..models.errors import AudioError

__all__ = ["SrtWriter"]


class SrtWriter(SubtitleWriter):
    """Numbered blocks `start --> end` (`HH:MM:SS,mmm`) and the words, separated by a blank line, UTF-8 with Unix line endings; what `SrtReader` reads back.

    >>> SrtWriter.stamp(3661.5)
    '01:01:01,500'
    """

    @staticmethod
    def stamp(seconds: float) -> str:
        """`HH:MM:SS,mmm` of a time in seconds, rounded to the millisecond."""
        ms = round(seconds * 1000)
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

    def write(self, cues: Sequence[Cue], path: Path, keep_lines: bool = False) -> Path:
        if not cues:
            raise AudioError("there are no cues to write", file=str(path), fix="give at least one cue")
        blocks = []
        for k, cue in enumerate(cues, 1):
            if cue.end < cue.start:
                raise AudioError(f"cue {k} ends before it starts ({cue.start:g} s to {cue.end:g} s)", file=str(path), fix="fix the times of that cue")
            words = "\n".join(cue.lines) if keep_lines and cue.lines else cue.text
            blocks.append(f"{k}\n{self.stamp(cue.start)} --> {self.stamp(cue.end)}\n{words}\n")
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text("\n".join(blocks), encoding="utf-8", newline="\n")
        return Path(path)
