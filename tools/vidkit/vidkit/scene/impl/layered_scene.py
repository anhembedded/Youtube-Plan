"""A scene made of layers drawn bottom to top."""
from __future__ import annotations

from vidkit.core import Composition, Ctx, Frame, PillowCanvas

from ..contracts.layer import Layer
from ..contracts.scene import Scene
from ..models.slots import PlacedLayer

__all__ = ["LayeredScene"]


class LayeredScene(Scene):
    """Draws every active layer on an opaque canvas of the theme background.

    >>> from vidkit.core import Theme
    >>> s = LayeredScene("SC-1", Composition(4, 4, 30, 1.0), ())
    >>> s.frame(0.0, Ctx(Theme(), None, None, None)).getpixel((0, 0))
    (18, 22, 26, 255)
    """

    def __init__(self, name: str, composition: Composition, layers: tuple[Layer, ...]) -> None:
        self._name, self._composition, self._layers = name, composition, tuple(layers)

    @property
    def name(self) -> str:
        return self._name

    @property
    def composition(self) -> Composition:
        return self._composition

    @property
    def layers(self) -> tuple[Layer, ...]:
        return self._layers

    def frame(self, t: float, ctx: Ctx) -> Frame:
        canvas = PillowCanvas(self._composition.size, ctx.theme.background)
        for layer in self._layers:
            if layer.active(t):
                layer.draw(canvas, t, ctx)
        return canvas.image

    def placed_layers(self) -> tuple[PlacedLayer, ...]:
        return tuple(PlacedLayer(layer, 0, self._name) for layer in self._layers)
