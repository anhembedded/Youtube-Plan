"""Reads the pause marks written in the voice-over cells of a Markdown script table."""
from __future__ import annotations

import re
from pathlib import Path

from ..contracts.pacing import PauseMarkReader
from ..models.errors import AudioError
from ..models.pacing import PauseMark
from .markdown_scene_sections import VOICE_LABEL, scene_voices

__all__ = ["MarkdownPauseMarkReader"]

TAGS = (("silence", ("lặng", "lang")), ("long", ("nghỉ dài", "nghi dai")), ("medium", ("nghỉ vừa", "nghi vua")), ("short", ("nghỉ ngắn", "nghi ngan")))


class MarkdownPauseMarkReader(PauseMarkReader):
    """In the voice-over cell of a scene, `[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]` and `[lặng]` mark a pause after the words written before the tag (other bracketed tags, such as
    `[FX-01]`, are not pauses and are ignored; the accents may be left out). The same table and cell as `MarkdownScriptVoiceReader` (or, when the table has no scene rows, the same `- **Lời đọc:**` bullet of each scene sub-heading), whose word count the marks use.

    >>> MarkdownPauseMarkReader().read.__name__
    'read'
    """

    def __init__(self, heading: str = r"^## 2\.", name_pattern: str = r"SC-\d+", column: int = 2, voice_label: str = VOICE_LABEL) -> None:
        try:
            self._heading, self._name, self._column = re.compile(heading, re.M), re.compile(name_pattern), column
            re.compile(voice_label)
            self._label = voice_label
        except re.error as e:
            raise AudioError(f"a pattern of the script template is not valid: {e}", fix="fix `heading` or `name_pattern`") from e

    def read(self, script: Path) -> tuple[PauseMark, ...]:
        text = Path(script).read_text(encoding="utf-8")
        m = self._heading.search(text)
        if not m:
            raise AudioError("the script has no scene table", file=str(script), fix=f"add a table under a heading that matches {self._heading.pattern!r}")
        body = re.split(r"^## ", text[m.end():], maxsplit=1, flags=re.M)[0]
        marks, cells_seen = [], False
        for line in body.splitlines():
            cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            found = self._name.match(cells[0]) if cells else None
            if not found or len(cells) <= self._column:
                continue
            cells_seen = True
            marks += self._marks(found.group(0), cells[self._column])
        if not cells_seen:
            for name, cell in scene_voices(body, self._name, self._label):
                marks += self._marks(name, cell)
        return tuple(marks)

    def _marks(self, name: str, cell: str) -> list[PauseMark]:
        found = []
        for tag in re.finditer(r"\[([^\]]*)\]", cell):
            kind = self._kind(tag.group(1))
            if kind:
                found.append(PauseMark(name, len(re.sub(r"\[[^\]]*\]", "", cell[:tag.start()]).split()), kind))
        return found

    @staticmethod
    def _kind(tag: str) -> str | None:
        words = " ".join(tag.lower().split())
        return next((kind for kind, names in TAGS if words in names), None)
