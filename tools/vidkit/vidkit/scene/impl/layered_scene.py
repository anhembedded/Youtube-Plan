"""A scene made of layers drawn bottom to top."""
from __future__ import annotations

from vidkit.core import CanvasFactory, Composition, Ctx, Frame

from ..contracts.layer import Layer
from ..contracts.scene import Scene
from ..models.errors import SceneError
from ..models.slots import PlacedLayer

__all__ = ["LayeredScene"]


class LayeredScene(Scene):
    """Draws every active layer on an opaque canvas of the theme background.

    >>> from vidkit.core import PillowCanvasFactory, Theme
    >>> s = LayeredScene("SC-1", Composition(4, 4, 30, 1.0), ())
    >>> s.frame(0.0, Ctx(Theme(), None, None, None, PillowCanvasFactory())).getpixel((0, 0))
    (18, 22, 26, 255)
    """

    def __init__(self, name: str, composition: Composition, layers: tuple[Layer, ...], canvas_factory: CanvasFactory | None = None) -> None:
        self._name, self._composition, self._layers, self._canvas_factory = name, composition, tuple(layers), canvas_factory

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
        factory = self._canvas_factory or ctx.canvas_factory
        if factory is None:
            raise SceneError("no CanvasFactory provided", scene=self._name, fix="pass canvas_factory or set ctx.canvas_factory")
        canvas = factory.create(self._composition.size, ctx.theme.background)
        for layer in self._layers:
            if layer.active(t):
                layer.draw(canvas, t, ctx)
        return canvas.image

    def placed_layers(self) -> tuple[PlacedLayer, ...]:
        return tuple(PlacedLayer(layer, 0, self._name) for layer in self._layers)
