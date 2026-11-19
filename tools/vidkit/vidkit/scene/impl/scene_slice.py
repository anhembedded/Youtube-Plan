"""A run of frames of a scene shown as a scene of its own (VK-59)."""
from __future__ import annotations

from vidkit.core import Composition, Ctx, Frame

from ..contracts.layer import Layer
from ..contracts.scene import Scene
from ..models.errors import SceneError
from ..models.slots import PlacedLayer

__all__ = ["SceneSlice"]


class SceneSlice(Scene):
    """Frames `first_frame` to `first_frame + frames - 1` of `scene`, drawn exactly as the whole scene draws them (same pixels, joins between its scenes included) and
    numbered from 0, so a renderer can write the part of a video that one scene occupies.

    >>> from .layered_scene import LayeredScene
    >>> whole = LayeredScene("A", Composition(4, 4, 10, 1.0), ())
    >>> part = SceneSlice(whole, 2, 5, "A part")
    >>> (part.name, part.composition.frames, part.composition.seconds)
    ('A part', 5, 0.5)
    """

    def __init__(self, scene: Scene, first_frame: int, frames: int, name: str | None = None) -> None:
        total = scene.composition.frames
        if first_frame < 0 or frames < 1 or first_frame + frames > total:
            raise SceneError(f"frames {first_frame} to {first_frame + frames - 1} are not inside the {total} frames of {scene.name}", scene=scene.name,
                             fix="ask for frames inside the scene")
        c = scene.composition
        self._scene, self._first, self._name = scene, first_frame, name or scene.name
        self._composition = Composition(c.width, c.height, c.fps, frames / c.fps)

    @property
    def name(self) -> str:
        return self._name

    @property
    def composition(self) -> Composition:
        return self._composition

    @property
    def layers(self) -> tuple[Layer, ...]:
        return self._scene.layers

    def placed_layers(self) -> tuple[PlacedLayer, ...]:
        return tuple(PlacedLayer(p.layer, p.offset - self._first, p.scene_name) for p in self._scene.placed_layers())

    def frame(self, t: float, ctx: Ctx) -> Frame:
        return self._scene.frame(t + self._first / self._composition.fps, ctx)

    def clear_cache(self) -> None:
        self._scene.clear_cache()
