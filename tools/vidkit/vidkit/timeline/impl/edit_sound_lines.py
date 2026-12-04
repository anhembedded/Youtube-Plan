"""The voice, sound and subtitle parts of a compiled edit: plain tuples sorted by second (VK-166, VK-167 input)."""
from __future__ import annotations

from ..models import EditClip, EditDefaults, PlacedClip

__all__ = ["sound_lines", "subtitle_lines", "voice_lines"]


def voice_lines(clips: tuple[EditClip, ...], placed: dict[str, PlacedClip]) -> tuple[tuple[str, float, float, float], ...]:
    """`(file, start, seconds, gain_db)` of every voice clip; the gain is the offset from the measured level of the line (0 when not written).

    >>> c = EditClip("T1", "voice", audio="t1.mp3", start=None)
    >>> voice_lines((c,), {"T1": PlacedClip("T1", 1.0, 3.5)})
    (('t1.mp3', 1.0, 2.5, 0.0),)
    """
    rows = [(c.audio or "", placed[c.id].start, placed[c.id].end - placed[c.id].start, c.gain_db or 0.0) for c in clips if c.kind == "voice"]
    return tuple(sorted(rows, key=lambda r: r[1]))


def sound_lines(clips: tuple[EditClip, ...], placed: dict[str, PlacedClip], defaults: EditDefaults
                ) -> tuple[tuple[str, float, float, str, float, float, float, bool], ...]:
    """`(file, start, seconds, kind, level_db, fade_in, fade_out, loop)` of every `sfx` and `bgm` clip. `level_db` of an effect is the offset from the pack's effect
    level; for a bed it is the dB under the voice (`below_voice_db`, or the pack's default).

    >>> d = EditDefaults("FX-11", 0.5, (), "smooth", (12.0, 30.0), 22.0)
    >>> sound_lines((EditClip("M1", "bgm", sound="BGM-01", duration="end"),), {"M1": PlacedClip("M1", 0.0, 9.0)}, d)[0][3:5]
    ('bgm', 22.0)
    """
    rows = []
    for c in clips:
        if c.kind not in ("sfx", "bgm"):
            continue
        p = placed[c.id]
        level = (c.below_voice_db if c.below_voice_db is not None else defaults.bed_default_db) if c.kind == "bgm" else (c.gain_db or 0.0)
        rows.append((c.sound or "", p.start, p.end - p.start, c.kind, level, c.fade_in or 0.0, c.fade_out or 0.0, c.loop))
    return tuple(sorted(rows, key=lambda r: r[1]))


def subtitle_lines(clips: tuple[EditClip, ...], placed: dict[str, PlacedClip]) -> tuple[tuple[float, float, str], ...]:
    """`(start, end, text)` of every voice clip that has a `text` and does not switch its subtitle off.

    >>> c = EditClip("T1", "voice", audio="a.mp3", text="Hello", subtitle=True)
    >>> subtitle_lines((c,), {"T1": PlacedClip("T1", 0.5, 1.5)})
    ((0.5, 1.5, 'Hello'),)
    """
    rows = [(placed[c.id].start, placed[c.id].end, c.text) for c in clips if c.kind == "voice" and c.text and c.subtitle]
    return tuple(sorted(rows, key=lambda r: r[0]))
