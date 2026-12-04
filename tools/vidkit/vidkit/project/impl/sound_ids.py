"""The name of a sound in a scene file: an id (`SFX-12`), or the `.mp3` file itself when a timeline names it by path (EPIC-041E)."""
from __future__ import annotations

from pathlib import Path

__all__ = ["is_sound_path", "logical_id", "names_cue"]


def is_sound_path(sound: str) -> bool:
    """True when the name is a file (ends in `.mp3`, any case), not an id.

    >>> (is_sound_path("/a/SFX-01_x.MP3"), is_sound_path("SFX-01"))
    (True, False)
    """
    return sound.lower().endswith(".mp3")


def logical_id(sound: str) -> str:
    """The id a sound answers to in the lints: the part of the file name before the first `_` for a path (`SFX-12_door.mp3` is `SFX-12`), else the name itself.

    >>> (logical_id("/a/b/SFX-12_door_take2.mp3"), logical_id("SFX-12"))
    ('SFX-12', 'SFX-12')
    """
    return Path(sound).name.split("_")[0] if is_sound_path(sound) else sound


def names_cue(sound: str, cue_path: Path) -> bool:
    """True when the scene-file name `sound` is the file of a cue: the same file for a path, a file named `<id>_...` for an id.

    >>> (names_cue("/a/x.mp3", Path("/a/x.mp3")), names_cue("SFX-01", Path("/q/SFX-01_a.mp3")), names_cue("SFX-01", Path("/q/SFX-02_a.mp3")))
    (True, True, False)
    """
    return cue_path == Path(sound) if is_sound_path(sound) else cue_path.name.startswith(f"{sound}_")
