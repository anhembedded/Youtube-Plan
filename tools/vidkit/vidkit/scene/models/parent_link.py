"""The value that says one layer follows another (VK-128, D-199 section 3.1)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["ParentLink"]


@dataclass(frozen=True)
class ParentLink:
    """`layer` follows `parent`, offset by `(dx, dy)` pixels in the parent's frame of reference.

    >>> ParentLink("label", "photo", (0.0, 40.0)).parent
    'photo'
    """
    layer: str
    parent: str
    offset: tuple[float, float] = (0.0, 0.0)
