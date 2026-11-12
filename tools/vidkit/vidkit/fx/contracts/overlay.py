"""The abstract overlay: an effect layer drawn over a picture."""
from __future__ import annotations

from abc import abstractmethod

from vidkit.core import Effect
from vidkit.scene import Layer

__all__ = ["Overlay"]


class Overlay(Layer, Effect):
    """A layer that is also a catalogued effect, with a span and an amount that fades in and out (`fx_id`, `title` come from `Effect`). `moving` is False unless
    the effect overrides it: an effect says it moves only when its own picture changes while it is shown (VK-15).

    >>> sorted(Overlay.__abstractmethods__)
    ['amount', 'draw', 'fx_id', 'kind', 'source', 'span', 'text', 'title']
    """

    @abstractmethod
    def amount(self, t: float) -> float:
        """How visible the effect is at scene time `t`, 0..1 (0 outside its span)."""
