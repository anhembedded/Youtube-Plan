"""A flat view of a scene for lint rules: every layer with its scene name and its span in video seconds."""
from __future__ import annotations

from vidkit.scene import Scene

from ..models.timeline_item import Item

__all__ = ["items"]


def items(scene: Scene) -> list[Item]:
    """Every layer of `scene` (also those inside a sequence) with times in video seconds.

    >>> from vidkit.core import Composition
    >>> from vidkit.scene import LayeredScene
    >>> items(LayeredScene("S", Composition(4, 4, 10, 1.0), ()))
    []
    """
    fps = scene.composition.fps
    out = []
    for placed in scene.placed_layers():
        origin = placed.offset / fps
        span = placed.layer.span
        out.append(Item(placed.layer, placed.scene_name, origin + span[0], origin + span[1], origin))
    return out
