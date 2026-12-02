"""Parent-and-child motion: a layer that follows another layer (VK-128, D-199 section 3.1)."""
from __future__ import annotations

import math

from vidkit.core import Span, VidkitError

from ..contracts.layer_motion import LayerMotion
from ..contracts.parent_registry import ParentRegistry
from ..models.parent_link import ParentLink

__all__ = ["ParentedMotion", "StandardParentRegistry"]

_Sample = tuple[float, float, float, float, float]


class ParentedMotion(LayerMotion):
    """Adds a parent's motion to a child's: positions add, scales and opacities multiply, rotations add.

    The offset is rotated and scaled with the parent, so a label stays at the same place on a moving photo.

    >>> from vidkit.scene import KeyframeLayerMotion
    >>> parent = KeyframeLayerMotion(((0.0, 0.0, 0.0, 1.0, 1.0, 0.0), (1.0, 100.0, 0.0, 1.0, 1.0, 0.0)))
    >>> ParentedMotion(None, parent, Span(0.0, 2.0), (0.0, 10.0)).sample(1.0, Span(0.0, 2.0))
    (100.0, 10.0, 1.0, 1.0, 0.0)
    """

    def __init__(self, own: LayerMotion | None, parent: LayerMotion, parent_span: Span, offset: tuple[float, float] = (0.0, 0.0)) -> None:
        self._own, self._parent, self._parent_span, self._offset = own, parent, parent_span, offset

    @property
    def own(self) -> LayerMotion | None:
        """The child's own motion before the parent's is added."""
        return self._own

    def sample(self, t: float, span: Span) -> _Sample:
        pdx, pdy, psc, pop, prot = self._parent.sample(t, self._parent_span)
        cdx, cdy, csc, cop, crot = self._own.sample(t, span) if self._own is not None else (0.0, 0.0, 1.0, 1.0, 0.0)
        rad = math.radians(prot)
        ox, oy = self._offset[0] * psc, self._offset[1] * psc
        rx, ry = ox * math.cos(rad) - oy * math.sin(rad), ox * math.sin(rad) + oy * math.cos(rad)
        return (pdx + cdx + rx, pdy + cdy + ry, psc * csc, pop * cop, prot + crot)


class StandardParentRegistry(ParentRegistry):
    """The registry of one scene.

    >>> r = StandardParentRegistry()
    >>> r.declare("photo", None, Span(0.0, 2.0), "/layers/0")
    >>> r.follow(ParentLink("label", "photo"), None, "/layers/1").sample(0.5, Span(0.0, 2.0))
    (0.0, 0.0, 1.0, 1.0, 0.0)
    """

    def __init__(self) -> None:
        self._known: dict[str, tuple[LayerMotion | None, Span]] = {}

    def declare(self, layer_id: str, motion: LayerMotion | None, span: Span, pointer: str) -> None:
        if layer_id in self._known:
            raise VidkitError(f"two layers are named {layer_id!r} (at {pointer})", fix=f"give each layer of the scene its own `id`; rename the one at {pointer}")
        self._known[layer_id] = (motion, span)

    def follow(self, link: ParentLink, own: LayerMotion | None, pointer: str) -> LayerMotion:
        if link.parent not in self._known:
            known = ", ".join(sorted(self._known)) or "none yet"
            raise VidkitError(f"`follow: {link.parent}` at {pointer} names no earlier layer (declared so far: {known})",
                              fix=f"give the parent an `id: {link.parent}` and write it before the layer at {pointer}")
        motion, span = self._known[link.parent]
        return ParentedMotion(own, motion if motion is not None else _Still(), span, link.offset)


class _Still(LayerMotion):
    """A parent that does not move (used when the parent has no motion of its own)."""

    def sample(self, t: float, span: Span) -> _Sample:
        return (0.0, 0.0, 1.0, 1.0, 0.0)
