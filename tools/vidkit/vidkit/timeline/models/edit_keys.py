"""The keys a `timeline.json` may have, by level; `docs/schema/timeline.schema.json` has the same sets (a test compares both ways, VK-162)."""
from __future__ import annotations

__all__ = ["CLIP_KEYS", "clip_keys", "FILE_KEYS", "FRAME_KEYS", "PICTURE_KEYS", "REF_KEYS", "TRACK_KEYS", "TRANSITION_KEYS"]

FILE_KEYS = ("$schema", "comment", "schema", "pictures", "clips", "motions", "loudness", "tracks")
PICTURE_KEYS = ("file", "tone", "subjects")
TRACK_KEYS = ("name", "kind", "clips")
FRAME_KEYS = ("box", "focus", "zoom", "anchor")
REF_KEYS = ("after", "with", "plus")
TRANSITION_KEYS = ("fx", "seconds")
_COMMON = ("id", "comment", "start", "end", "duration", "layer")
CLIP_KEYS = (
    ("video", _COMMON + ("picture", "frame", "move", "source", "transition")),
    ("overlay", _COMMON + ("source",)),
    ("voice", _COMMON + ("audio", "text", "subtitle", "gain_db")),
    ("sfx", _COMMON + ("sound", "gain_db", "fade_in", "fade_out")),
    ("bgm", _COMMON + ("sound", "below_voice_db", "fade_in", "fade_out", "loop")),
)


def clip_keys(kind: str) -> tuple[str, ...]:
    """The keys a clip of this track kind may have.

    >>> "audio" in clip_keys("voice"), "audio" in clip_keys("video")
    (True, False)
    """
    return dict(CLIP_KEYS)[kind]
