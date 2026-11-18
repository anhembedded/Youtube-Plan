"""Reads the voice-over of each scene from a Markdown script: a table, or a sub-heading per scene."""
from __future__ import annotations

import re
from pathlib import Path

from ..contracts.speech import ScriptVoiceReader
from ..models.errors import AudioError
from .markdown_scene_sections import VOICE_LABEL, scene_voices

__all__ = ["MarkdownScriptVoiceReader"]


class MarkdownScriptVoiceReader(ScriptVoiceReader):
    """The table under the heading that matches `heading`: each row whose first cell matches `name_pattern` gives a scene, and its voice-over is the cell
    at `column` (0-based) with bracketed tags such as `[FX-01]` removed (a tag touching a word leaves the word whole) and `\\|` read as a pipe inside the cell. The words that belong to a niche's script template are parameters (D-076).

    >>> MarkdownScriptVoiceReader().read.__name__
    'read'
    """

    def __init__(self, heading: str = r"^## 2\.", name_pattern: str = r"SC-\d+", column: int = 2, voice_label: str = VOICE_LABEL) -> None:
        try:
            self._heading, self._name, self._column = re.compile(heading, re.M), re.compile(name_pattern), column
            re.compile(voice_label)
            self._label = voice_label
        except re.error as e:
            raise AudioError(f"a pattern of the script template is not valid: {e}", fix="fix `heading` or `name_pattern`") from e

    def read(self, script: Path) -> list[tuple[str, str]]:
        p = Path(script)
        if not p.is_file():
            raise AudioError(f"script file not found: {p.name}", file=str(script), fix="point inputs.script at the script file")
        text = p.read_text(encoding="utf-8")
        m = self._heading.search(text)
        if not m:
            raise AudioError("the script has no scene table", file=str(script), fix=f"add a table under a heading that matches {self._heading.pattern!r}")
        body = re.split(r"^## ", text[m.end():], maxsplit=1, flags=re.M)[0]
        rows = []
        for line in body.splitlines():
            cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            found = self._name.match(cells[0]) if cells else None
            if found and len(cells) > self._column:
                rows.append((found.group(0), " ".join(re.sub(r"\[[^\]]*\]", "", cells[self._column]).split())))
        if not rows:
            rows = [(n, re.sub(r"\[[^\]]*\]", "", v)) for n, v in scene_voices(body, self._name, self._label)]
            rows = [(n, " ".join(v.split())) for n, v in rows]
        if not rows:
            raise AudioError("the scene table has no scene rows", file=str(script), fix=f"start each row with a name that matches {self._name.pattern!r}, or give each scene a sub-heading that starts with it and a bullet `- **Lời đọc:** …`")
        return rows
