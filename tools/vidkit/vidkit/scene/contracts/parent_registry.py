"""Contract for resolving which layer follows which (VK-128, D-199 section 3.1)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Span

from ..models.parent_link import ParentLink
from .layer_motion import LayerMotion

__all__ = ["ParentRegistry"]


class ParentRegistry(ABC):
    """Remembers the motion of each named layer of one scene and builds the motion of a follower.

    A parent must be declared before its followers, so a cycle cannot be written.

    >>> sorted(ParentRegistry.__abstractmethods__)
    ['declare', 'follow']
    """

    @abstractmethod
    def declare(self, layer_id: str, motion: LayerMotion | None, span: Span, pointer: str) -> None:
        """Register `layer_id` with its own motion (`None` = does not move) and its span; a duplicate id raises `VidkitError`."""

    @abstractmethod
    def follow(self, link: ParentLink, own: LayerMotion | None, pointer: str) -> LayerMotion:
        """Return the motion of `link.layer`: its `own` motion added to the motion of `link.parent`; an unknown parent raises `VidkitError` naming `pointer`."""
