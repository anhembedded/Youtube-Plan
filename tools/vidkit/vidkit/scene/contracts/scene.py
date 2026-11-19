"""The abstract scene: a frame as a pure function of time (VK-01)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Composition, Ctx, Frame

from ..models.slots import PlacedLayer
from .layer import Layer

__all__ = ["Scene"]


class Scene(ABC):
    """A named set of layers on a composition.

    >>> sorted(Scene.__abstractmethods__)
    ['composition', 'frame', 'name', 'placed_layers']
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """A label such as `SC-1`, used in errors."""

    @property
    @abstractmethod
    def composition(self) -> Composition:
        """Size, fps and length."""

    @property
    def layers(self) -> tuple[Layer, ...]:
        """Layers from bottom to top (derived from `placed_layers()`)."""
        return tuple(p.layer for p in self.placed_layers())

    @abstractmethod
    def frame(self, t: float, ctx: Ctx) -> Frame:
        """The frame at second `t`; same inputs give the same pixels, in any call order."""

    @abstractmethod
    def placed_layers(self) -> tuple[PlacedLayer, ...]:
        """Every layer of the scene, and of the scenes inside it, with the frame where its scene starts; this is what `qa` reads."""

    @property
    def joins(self) -> tuple:
        """The joins between neighbouring scenes when the scene is a sequence, else none (a lint rule reads their transitions)."""
        return ()

    def clear_cache(self) -> None:
        """Clears transient render caches across layers in this scene (PRB-5, EPIC-016F)."""
        for layer in self.layers:
            layer.clear_cache()
