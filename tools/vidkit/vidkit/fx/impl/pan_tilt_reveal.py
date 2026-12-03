"""FX-02: the picture seen through a moving camera."""
from __future__ import annotations

from vidkit.core import Affine, Camera, Canvas, Ctx, ImageSampler, Picture, Rect, Span
from vidkit.scene import LayerKind

from .drawing import warp_in
from ..contracts.overlay import Overlay

__all__ = ["PanTiltReveal"]


class PanTiltReveal(Overlay):
    """Draws `picture` through a shared `camera` (keys give the pan, tilt and zoom), sampled by an injected `ImageSampler`. It paints the whole frame, so it
    is the bottom layer, like `ImageLayer`; unlike it, the view can travel across the picture.

    >>> PanTiltReveal(None, None, None, "The Met", (0.0, 2.0)).fx_id
    'FX-02'
    """
    fx_id, title = "FX-02", "Pan and tilt reveal"
    kind, text = LayerKind.IMAGE, ""

    def __init__(self, picture: Picture, camera: Camera, sampler: ImageSampler, source: str, span: Span | tuple[float, float],
                 transparent: bool = False, subjects: tuple[Rect, ...] = ()) -> None:
        self._subjects = tuple(subjects)
        self._picture, self._camera, self._sampler, self._source, self._span = picture, camera, sampler, source, Span.from_value(span)
        self._transparent = bool(transparent)

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    def amount(self, t: float) -> float:
        return 1.0 if self._span[0] <= t < self._span[1] else 0.0

    def protected_regions(self, t: float, size: tuple[int, int]) -> tuple[Rect, ...]:
        """The `subjects` the scene file declares for this picture, mapped to the frame through the camera at `t`.

        >>> PanTiltReveal(None, None, None, "x", (0.0, 1.0)).protected_regions(0.0, (4, 4))
        ()
        """
        if not self._subjects:
            return ()
        transform = self._camera.transform_at(t)
        return tuple(transform.map_rect(r) for r in self._subjects)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self._transparent:
            canvas.paste(self._sampler.sample(self._picture, self._camera.crop_at(t), canvas.size), (0, 0))
            return
        crop = self._camera.crop_at(t)
        w, h = canvas.size
        to_frame = Affine.translate(-crop.left, -crop.top).then(Affine.scale(w / crop.width))
        canvas.composite(warp_in(ctx, to_frame, self._picture.image, (w, h)))

    def clear_cache(self) -> None:
        """Clears transient sampler cache (PRB-5, EPIC-016F)."""
        self._sampler.clear_cache()
