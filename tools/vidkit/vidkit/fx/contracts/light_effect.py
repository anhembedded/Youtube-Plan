"""Contracts for the named light and texture effects (VK-132, D-199 section 3.5)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

from ..models.effect_spec import EffectSpec

__all__ = ["LightEffect", "LightEffectCatalogue"]


class LightEffect(ABC):
    """One effect: takes the RGB picture drawn so far and returns it changed; pure in `(image, t)`.

    >>> LightEffect.apply.__name__
    'apply'
    """

    @abstractmethod
    def apply(self, image: Image.Image, t: float, local: float) -> Image.Image:
        """The changed picture; `t` is scene time, `local` is 0 to 1 across the layer's span."""

    @abstractmethod
    def describe(self) -> str:
        """The name and numbers in one line, for `--info`."""


class LightEffectCatalogue(ABC):
    """Builds effects from their specs and lists the names it knows.

    >>> LightEffectCatalogue.names.__name__
    'names'
    """

    @abstractmethod
    def make(self, spec: EffectSpec, pointer: str = "") -> LightEffect:
        """The effect for `spec`; an unknown name or a number out of range raises a `VidkitError` with `pointer` and a fix."""

    @abstractmethod
    def names(self) -> tuple[str, ...]:
        """Every effect name."""
