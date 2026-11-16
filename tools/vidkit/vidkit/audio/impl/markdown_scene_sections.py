"""Scenes written as sub-headings with labelled bullets, the alternative to a scene table in a Markdown script."""
from __future__ import annotations

import re

__all__ = ["VOICE_LABEL", "scene_voices"]

VOICE_LABEL = r"lời đọc|voice-over|voice"
BULLET = r"^\s*[-*]\s+\*\*(?P<label>[^*]+?)\s*:?\*\*\s*:?\s*(?P<text>.*)$"


def scene_voices(body: str, name: re.Pattern[str], label: str = VOICE_LABEL) -> list[tuple[str, str]]:
    """The scenes of `body` (the text under the script heading) written as a sub-heading whose text starts with a scene name, for example
    `### SC-1 · 0:00–0:10 (S)`, followed by bullets `- **Lời đọc:** the words`. Returns (name, raw voice-over) in order; the voice-over is the text of the bullet
    whose label matches `label` (case-insensitive) and the lines that continue it, up to the next bullet or heading, joined by one space; bracketed tags stay in the
    text for the caller. A scene with no such bullet gives an empty text. A heading that does not start with a scene name ends the scene before it.

    >>> scene_voices("### SC-1 · 0-8\\n- **Lời đọc:** Xin chào\\n  bạn\\n- **Hình:** a\\n", re.compile(r"SC-\\d+"))
    [('SC-1', 'Xin chào bạn')]
    """
    wanted = re.compile(rf"^(?:{label})$", re.I)
    scenes: list[tuple[str, list[str]]] = []
    name_found, in_voice = None, False
    for line in body.splitlines():
        head = re.match(r"^#{3,}\s+(.*)$", line)
        if head:
            name_found = name.match(head.group(1).strip().strip("*_` "))
            in_voice = False
            if name_found:
                scenes.append((name_found.group(0), []))
            continue
        if name_found is None:
            continue
        bullet = re.match(BULLET, line)
        if bullet:
            in_voice = bool(wanted.match(bullet.group("label").strip()))
            if in_voice:
                scenes[-1][1].append(bullet.group("text"))
        elif in_voice and not re.match(r"^\s*[-*]\s", line):
            scenes[-1][1].append(line)
        elif re.match(r"^\s*[-*]\s", line):
            in_voice = False
    return [(n, " ".join(" ".join(parts).split())) for n, parts in scenes]
