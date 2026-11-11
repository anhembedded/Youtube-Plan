"""The abstract layer of a scene (SAD section 5)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Canvas, Ctx

__all__ = ["Layer"]


class Layer(ABC):
    """One drawable thing with a time span and the metadata lint reads.

    `kind` is `image`, `text` or `source_line`; `source` is the credit of an image layer (empty for other kinds); `text` is the string the layer shows (empty for image layers).

    >>> sorted(Layer.__abstractmethods__)
    ['draw', 'kind', 'source', 'span', 'text']
    """

    @property
    @abstractmethod
    def kind(self) -> str:
        """`image`, `text` or `source_line`."""

    @property
    @abstractmethod
    def span(self) -> tuple[float, float]:
        """Start and end second; the layer is drawn for `start <= t < end`."""

    @property
    @abstractmethod
    def source(self) -> str:
        """The credit an image layer shows (empty for other kinds)."""

    @property
    @abstractmethod
    def text(self) -> str:
        """The string the layer shows (empty for image layers)."""

    @abstractmethod
    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        """Draw onto `canvas` at second `t`; must not change any state shared between frames."""

    def active(self, t: float) -> bool:
        start, end = self.span
        return start <= t < end
