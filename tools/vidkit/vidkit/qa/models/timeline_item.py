"""A layer placed on the video's timeline, as lint rules see it."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.scene import Layer

__all__ = ["Item"]


@dataclass(frozen=True)
class Item:
    """A layer, the scene that holds it, its span in video seconds and the video second its scene starts at.

    >>> Item(None, "SC-1", 1.0, 2.0, 0.0).end
    2.0
    """
    layer: Layer
    scene: str
    start: float
    end: float
    origin: float
