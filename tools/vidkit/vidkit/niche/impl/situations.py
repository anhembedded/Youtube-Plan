"""The use cases of the other four situations: comparison, map journey, archive photo and timeline (VK-37)."""
from __future__ import annotations

from vidkit.core import CameraFactory, CameraKey, ImageSampler, VidkitError
from vidkit.fx import ImageLayer, MapJourney, PanTiltReveal, SourceLineLayer, SplitCompare, TextLayer, Timeline
from vidkit.scene import LayeredScene, Scene

from ..contracts.use_case import UseCase
from ..models.requests import ArchivePhotoRequest, ComparisonRequest, MapJourneyRequest, TimelineRequest

__all__ = ["ArchivePhotoUseCase", "ComparisonUseCase", "MapJourneyUseCase", "TimelineUseCase"]


def _need(text: str, name: str) -> None:
    """A source line is required: a picture without one cannot be credited (VK-16)."""
    if not text.strip():
        raise VidkitError(f"the {name} of the scene is empty", fix=f"give the {name} of the picture")


class ComparisonUseCase(UseCase):
    """Two details one above the other (FX-06) under a source line, for the whole scene.

    >>> ComparisonUseCase(None).build.__name__
    'build'
    """

    def __init__(self, sampler: ImageSampler) -> None:
        self._sampler = sampler

    def build(self, request: ComparisonRequest) -> Scene:
        _need(request.source, "source")
        span, extra = (0.0, request.composition.seconds), {}
        if request.real_widths is not None:
            extra["real_widths"] = request.real_widths
        if request.labels is not None:
            extra["labels"] = request.labels
        split = SplitCompare(request.picture_a, request.picture_b, request.box_a, request.box_b, self._sampler, request.source, span, **extra)
        return LayeredScene("SC-1", request.composition, (split, SourceLineLayer(request.source, span)))


class MapJourneyUseCase(UseCase):
    """A map seen through a fixed camera (FX-02) with a route drawn over it (FX-08) and a source line.

    >>> MapJourneyUseCase(None, None).build.__name__
    'build'
    """

    def __init__(self, sampler: ImageSampler, cameras: CameraFactory) -> None:
        self._sampler, self._cameras = sampler, cameras

    def build(self, request: MapJourneyRequest) -> Scene:
        _need(request.source, "source")
        if len(request.points) < 2:
            raise VidkitError("a route needs at least two points", fix="give the places the route runs through, in picture pixels")
        width, height = request.picture.image.size
        box = request.box
        if not (0 <= box.cx <= width and 0 <= box.cy <= height):
            raise VidkitError("the camera looks at a point outside the map picture", fix="put the focal point of the box inside the picture")
        comp = request.composition
        keys = [CameraKey(0.0, request.box), CameraKey(comp.seconds, request.box)]
        camera = self._cameras.build(keys, request.picture.image.size, (comp.width, comp.height))
        span = (0.0, comp.seconds)
        layers = (PanTiltReveal(request.picture, camera, self._sampler, request.source, span), MapJourney(camera, request.points, span), SourceLineLayer(request.source, span))
        return LayeredScene("SC-1", comp, layers)


class ArchivePhotoUseCase(UseCase):
    """An archive photograph with a slow push, a caption and a source line that says `(archive photo)`.

    >>> ArchivePhotoUseCase().build.__name__
    'build'
    """

    def build(self, request: ArchivePhotoRequest) -> Scene:
        _need(request.source, "source")
        span, source = (0.0, request.composition.seconds), f"{request.source} {request.note}".strip()
        return LayeredScene("SC-1", request.composition, (ImageLayer(request.picture, span, source), SourceLineLayer(source, span), TextLayer(request.caption, span)))


class TimelineUseCase(UseCase):
    """A backdrop with a timeline drawn over it (FX-15) and a source line.

    >>> TimelineUseCase().build.__name__
    'build'
    """

    def build(self, request: TimelineRequest) -> Scene:
        _need(request.source, "source")
        span = (0.0, request.composition.seconds)
        timeline = Timeline(request.entries, span, request.figure)
        return LayeredScene("SC-1", request.composition, (ImageLayer(request.picture, span, request.source), timeline, SourceLineLayer(request.source, span)))
