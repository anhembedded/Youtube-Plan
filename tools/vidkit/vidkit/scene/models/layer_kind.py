"""Closed set of layer kinds declared by the Layer contract (PRB-9, EPIC-016G)."""
from __future__ import annotations

from enum import Enum

__all__ = ["LayerKind"]


class LayerKind(str, Enum):
    """What role a layer plays in a scene, used by lint rules and contract tests.

    >>> (LayerKind.IMAGE.value, LayerKind.TEXT == "text")
    ('image', True)
    """

    IMAGE = "image"             # paints a primary visual or plate; requires a matching source credit
    TEXT = "text"               # title, subtitle, card, caption or chart checked for text overlap
    SOURCE_LINE = "source_line" # credit line matching an image layer's source
    OVERLAY = "overlay"         # visual annotation (loupe, spotlight, bracket, journey, track)
    TRANSITION = "transition"   # cross-dissolve between two layers
    LEGACY = "legacy"           # wrapped legacy draw function with unknown metadata
