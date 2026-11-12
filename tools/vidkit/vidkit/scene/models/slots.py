"""Whole-frame placement values of a sequence (CONTRACTS section 1.1: offsets are integer frames)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from .errors import SceneError

if TYPE_CHECKING:
    from ..contracts.transition import Transition

__all__ = ["Slot", "Join", "PlacedLayer"]


@dataclass(frozen=True)
class Slot:
    """Where a scene sits in the video: first frame and length, in whole frames.

    >>> Slot(30, 90).start
    30
    """
    start: int
    frames: int

    def __post_init__(self) -> None:
        if self.start < 0 or self.frames < 1:
            raise SceneError(f"slot start {self.start} and length {self.frames} are not usable", fix="use start >= 0 and at least one frame")


@dataclass(frozen=True)
class Join:
    """How a scene meets the next: `frames` of overlap and the transition that mixes them. `frames = 0` is a hard cut.

    >>> Join(0).frames
    0
    """
    frames: int
    transition: Transition | None = None

    def __post_init__(self) -> None:
        if self.frames < 0 or (self.frames >= 1 and self.transition is None):
            raise SceneError(f"join of {self.frames} frames is not usable", fix="use 0 for a hard cut, or give a transition for 1 frame or more")


@dataclass(frozen=True)
class PlacedLayer:
    """A layer with the first frame of the scene that holds it (qa reads layers through this).

    >>> PlacedLayer(None, 30, "SC-2").offset
    30
    """
    layer: object
    offset: int
    scene_name: str
