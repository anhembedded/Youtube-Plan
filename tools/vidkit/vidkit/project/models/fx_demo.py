"""One effect demo clip: the scene and the sounds that go with it."""
from __future__ import annotations

from dataclasses import dataclass

from pathlib import Path

from vidkit.core import Picture, SoundCue
from vidkit.scene import Scene

__all__ = ["DemoArt", "FxDemo"]


@dataclass(frozen=True)
class FxDemo:
    """`fx_id` and `title` name the effect shown, `scene` is what is rendered, `cues` are the sounds laid on it, `note` says in a line what to watch.

    >>> FxDemo("FX-01", "Micro push", None, (), "slow zoom").fx_id
    'FX-01'
    """
    fx_id: str
    title: str
    scene: Scene
    cues: tuple[SoundCue, ...]
    note: str


@dataclass(frozen=True)
class DemoArt:
    """The pictures and the folder of sound files the demos are made from.

    >>> DemoArt(None, None, None, Path("sfx")).sounds.name
    'sfx'
    """
    sword: Picture
    other: Picture
    route_map: Picture
    sounds: Path
