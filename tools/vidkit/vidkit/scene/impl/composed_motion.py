"""ComposedMotion: several motion sources of one layer as one transform (D-200 PRB-1, VK-141)."""
from __future__ import annotations

from typing import Sequence

from vidkit.core import Span

from ..contracts.layer_motion import LayerMotion

__all__ = ["ComposedMotion"]


class ComposedMotion(LayerMotion):
    """Adds positions and rotations and multiplies scales and opacities of its parts, in the order given.

    >>> from vidkit.scene import KeyframeLayerMotion
    >>> a = KeyframeLayerMotion(((0.0, 10.0, 0.0, 1.0, 1.0, 0.0),))
    >>> b = KeyframeLayerMotion(((0.0, 5.0, 2.0, 2.0, 0.5, 0.0),))
    >>> ComposedMotion([a, b]).sample(0.0, Span(0.0, 1.0))
    (15.0, 2.0, 2.0, 0.5, 0.0)
    """

    def __init__(self, parts: Sequence[LayerMotion]) -> None:
        self._parts = tuple(parts)

    @property
    def parts(self) -> tuple[LayerMotion, ...]:
        """The sources, in the order they are applied."""
        return self._parts

    @property
    def eases(self) -> tuple:
        """The named easings of every part, for `--info`."""
        return tuple(e for p in self._parts for e in getattr(p, "eases", ()))

    def detail_at(self, t: float) -> str | None:
        """What each part reports at `t`, joined."""
        out = [d for d in (getattr(p, "detail_at", lambda _t: None)(t) for p in self._parts) if d]
        return "; ".join(out) or None

    def sample(self, t: float, span: Span) -> tuple[float, float, float, float, float]:
        dx = dy = rot = 0.0
        sc = op = 1.0
        for p in self._parts:
            x, y, s, o, r = p.sample(t, span)
            dx, dy, sc, op, rot = dx + x, dy + y, sc * s, op * o, rot + r
        return (dx, dy, sc, op, rot)
