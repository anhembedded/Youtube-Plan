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
        out.extend(_with_children(placed.layer, placed.scene_name, origin, origin + placed.layer.span[0], origin + placed.layer.span[1]))
    return out


def _with_children(layer, scene: str, origin: float, start: float, end: float) -> list[Item]:
    """`layer` and, when it holds layers of its own (a group), those too, each cut to the span of its holder, so every lint rule sees them."""
    found = [Item(layer, scene, start, end, origin)]
    for child in getattr(layer, "children", ()):
        found.extend(_with_children(child, scene, origin, max(start, origin + child.span[0]), min(end, origin + child.span[1])))
    return found
