"""The use case "one object": a picture with a slow push, a caption and a source line."""
from __future__ import annotations

from vidkit.fx import ImageLayer, SourceLineLayer, TextLayer
from vidkit.scene import LayeredScene, Scene

from ..contracts.use_case import UseCase
from ..models.requests import SingleObjectRequest
from .requirements import need_text

__all__ = ["SingleObjectUseCase"]


class SingleObjectUseCase(UseCase):
    """Layers from bottom to top: image (FX-01), source line, caption.

    >>> SingleObjectUseCase().build.__name__
    'build'
    """

    def build(self, request: SingleObjectRequest) -> Scene:
        need_text(request.source, "source")
        span = (0.0, request.composition.seconds)
        layers = (ImageLayer(request.picture, span, request.source), SourceLineLayer(request.source, span), TextLayer(request.caption, span))
        return LayeredScene("SC-1", request.composition, layers)
