"""Reads SRT subtitle files."""
from __future__ import annotations

import re
from pathlib import Path

from ..contracts.speech import SubtitleReader
from ..models.cue import Cue
from ..models.errors import AudioError

__all__ = ["SrtReader"]

TIME = r"(\d+):(\d+):(\d+)[,.](\d+)"


class SrtReader(SubtitleReader):
    """Blocks separated by a blank line: an optional number, a `start --> end` line, then the words (joined by spaces). Accepts Windows line endings and a
    byte-order mark; times are hours:minutes:seconds with `,` or `.` before the milliseconds.

    >>> SrtReader().read.__name__
    'read'
    """

    @staticmethod
    def _blocks(text: str) -> list[list[str]]:
        """The lines of each block: blocks are separated by one or more blank (or whitespace-only) lines."""
        blocks, current = [], []
        for line in text.splitlines():
            if line.strip():
                current.append(line)
            elif current:
                blocks.append(current)
                current = []
        return blocks + ([current] if current else [])

    def read(self, path: Path) -> list[Cue]:
        text = Path(path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        cues = []
        for lines in self._blocks(text):
            at = next((i for i, line in enumerate(lines) if "-->" in line), None)
            if at is None:
                continue
            m = re.match(rf"\s*{TIME}\s*-->\s*{TIME}", lines[at])
            if not m:
                raise AudioError(f"a time line is not valid: {lines[at]!r}", file=str(path), fix="write times as 00:00:01,500 --> 00:00:03,000")
            g = [int(x) for x in m.groups()]
            start, end = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
            words = " ".join(lines[at + 1:]).strip()
            if words:
                if end < start:
                    raise AudioError(f"a cue ends before it starts: {lines[at]!r}", file=str(path), fix="fix the times of that cue")
                cues.append(Cue(start, end, words))
        if not cues:
            raise AudioError("no subtitle cues found", file=str(path), fix="check that the file is an SRT with timed lines")
        return cues
