"""The abstract layer of a scene (SAD section 5)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Canvas, Ctx, FootageClip, Rect, Span

from ..models.layer_kind import LayerKind

__all__ = ["Layer"]


class Layer(ABC):
    """One drawable thing with a time span and the metadata lint reads.

    `kind` is a `LayerKind` (`IMAGE`, `TEXT`, `SOURCE_LINE`, `OVERLAY`, `TRANSITION`, `LEGACY`); `source` is the credit of an image layer (empty for other kinds); `text` is the string the layer shows (empty for image layers).

    >>> sorted(Layer.__abstractmethods__)
    ['draw', 'kind', 'source', 'span', 'text']
    """

    @property
    @abstractmethod
    def kind(self) -> LayerKind:
        """Role in the scene (`LayerKind`: IMAGE, TEXT, SOURCE_LINE, OVERLAY, TRANSITION, or LEGACY)."""

    @property
    @abstractmethod
    def span(self) -> Span:
        """Half-open interval `Span(start, end)` in scene seconds; the layer is drawn for `start <= t < end`."""

    @property
    @abstractmethod
    def source(self) -> str:
        """The credit an image layer shows (empty for other kinds)."""

    @property
    def source_parts(self) -> tuple[str, ...]:
        """Separate credits for a composite image, or empty for a single credit."""
        return ()

    @property
    def source_column(self) -> tuple[float, float] | None:
        """Horizontal frame fractions of a source line, if it is confined to a column."""
        return None

    @property
    @abstractmethod
    def text(self) -> str:
        """The string the layer shows (empty for image layers)."""

    @abstractmethod
    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        """Draw onto `canvas` at second `t`; must not change any state shared between frames."""

    @property
    def known(self) -> bool:
        """True when `moving`, `min_luma` and the other metadata can be trusted; a wrapped legacy function says False."""
        return True

    @property
    def moving(self) -> bool:
        """True when the layer changes with `t`; only meaningful when `known`."""
        return False

    @property
    def min_luma(self) -> float | None:
        """Lowest brightness (0..255) at the first and last frame of the layer, or None when it does not apply."""
        return None

    @property
    def plane(self) -> str | None:
        """Camera plane the layer belongs to, or None."""
        return None

    @property
    def transitions(self) -> tuple[Span, ...]:
        """Spans (scene time) where the layer is inside a valid transition."""
        return ()

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        """The pixels the layer's ink covers at `t` on a frame of `size`, or None when empty or unknown."""
        return None

    def protected_regions(self, t: float, size: tuple[int, int]) -> tuple[Rect, ...]:
        """Regions that text must not cover at `t`, in pixels of a frame of `size`; empty when the layer has none (a picture layer gives the `subjects` its scene file declares, VK-108)."""
        return ()

    def transform_at(self, t: float) -> tuple[float, float, float, float, float] | None:
        """Return `(dx, dy, scale, opacity, rotate_deg)` at scene second `t`, or None when not animated (VK-114)."""
        return None

    def motion_samples(self, times: tuple[float, ...], ctx: Ctx) -> tuple[tuple[float, float, float, float, bool], ...]:
        """Return `(t, x, y, speed_px_s, blur_active)` samples for `video-motion` without `qa` importing `fx`/`render` (VK-125)."""
        return ()

    @property
    def glyph_only(self) -> bool:
        """True when the layer draws only letter strokes and no panel behind them (a title, a subtitle); the contrast lint reads only such layers (VK-108)."""
        return False

    @property
    def blank(self) -> bool:
        """True when the layer draws nothing (a `null` handle), so a wrapper need not draw it (D-200 PRB-1)."""
        return False

    def active(self, t: float) -> bool:
        s = self.span
        return s.contains(t) if isinstance(s, Span) else s[0] <= t < s[1]

    def footage_clips(self) -> tuple[FootageClip, ...]:
        """The footage runs this layer draws from, wrapped layers included; the build prepares them before it draws frames (VK-95)."""
        return ()

    def clear_cache(self) -> None:
        """Clears transient render caches (PRB-5, EPIC-016F)."""
        pass

    @property
    def static_spans(self) -> tuple[Span, ...]:
        """Spans (scene time) within which consecutive frames of this layer are pixel-identical (CR-5, EPIC-016H)."""
        return ()
