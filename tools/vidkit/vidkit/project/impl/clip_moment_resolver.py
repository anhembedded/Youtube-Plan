"""Turns a time written on the clock of one clip into scene seconds: the start of the clip is 0 (VK-166, timeline design section 4.6)."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..contracts.video_builder import MomentResolver

__all__ = ["ClipMomentResolver"]


class ClipMomentResolver(MomentResolver):
    """A number `x` is `offset + x` scene seconds and `"end"` is `offset + length`; anything else is passed to the resolver of the scene, so the error stays the same.
    Nothing in a layer is rewritten: the times nested in `keys`, `emphasis` or `marks` follow the clip because the layer asks for each one by `scope.at`.

    >>> from .numeric_moment_resolver import NumericMomentResolver
    >>> r = ClipMomentResolver(NumericMomentResolver({}), 2.0, 3.0)
    >>> (r.at("S", 0.5), r.at("S", "end"))
    (2.5, 5.0)
    """

    def __init__(self, scene: MomentResolver, offset: float, length: float) -> None:
        if length <= 0:
            raise VidkitError(f"a clip of {length:g} s cannot hold a layer", fix="make the clip longer than 0 seconds")
        self._scene, self._offset, self._length = scene, float(offset), float(length)

    def at(self, scene: str, moment: object) -> float:
        if isinstance(moment, (int, float)) and not isinstance(moment, bool):
            return self._offset + float(moment)
        if moment == "end":
            return self._offset + self._length
        return self._scene.at(scene, moment)
