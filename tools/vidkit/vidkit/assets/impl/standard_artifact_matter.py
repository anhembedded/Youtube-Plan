"""The cut-out pipeline: mask, near-opaque and near-clear values snapped, optional erosion, edge colour clean-up, original pixels back in the opaque core, report (VK-93)."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageFilter

from ..contracts.matting import AlphaPredictor, ArtifactMatter, ForegroundEstimator
from ..models.errors import AssetError
from ..models.matting import Cutout, CutoutReport, CutoutSettings

__all__ = ["StandardArtifactMatter"]

LOSSLESS_MODES = ("RGB", "RGBA", "L", "LA", "P", "1")    # modes whose 8-bit values reach RGB unchanged; 16-bit, float and CMYK would be clipped or shifted
SOLID = 128             # alpha from which a pixel counts as part of the subject
THUMB = 256             # side of the mask copy the parts are counted on


def _count(mask: Image.Image) -> int:
    return mask.histogram()[255]


def _parts(alpha: Image.Image, min_share: float) -> int:
    """Separate 4-connected parts of the solid mask that hold at least `min_share` of the subject, counted on a small copy."""
    small = alpha.copy()
    small.thumbnail((THUMB, THUMB), Image.NEAREST)
    w, h = small.size
    left = {i for i, v in enumerate(small.tobytes()) if v >= SOLID}
    total, sizes = len(left), []
    while left:
        stack, size = [left.pop()], 0
        while stack:
            i = stack.pop()
            size += 1
            for j in (i - w, i + w, i - 1 if i % w else -1, i + 1 if i % w < w - 1 else -1):
                if j in left:
                    left.remove(j)
                    stack.append(j)
        sizes.append(size)
    return sum(1 for s in sizes if s >= max(1.0, total * min_share))


def _edges(solid: Image.Image) -> tuple[str, ...]:
    w, h = solid.size
    sides = {"top": (0, 0, w, 1), "bottom": (0, h - 1, w, h), "left": (0, 0, 1, h), "right": (w - 1, 0, w, h)}
    return tuple(name for name, box in sides.items() if solid.crop(box).getbbox() is not None)


class StandardArtifactMatter(ArtifactMatter):
    """Composes a mask model and an edge estimator; every pixel the mask holds opaque (alpha 255 after snapping) carries exactly the source's RGB, and that is checked.

    >>> from PIL import Image
    >>> from vidkit.assets import AlphaPredictor, CutoutSettings
    >>> class Left(AlphaPredictor):
    ...     def alpha(self, image):
    ...         mask = Image.new("L", image.size, 0); mask.paste(255, (0, 0, 2, 4)); return mask
    >>> StandardArtifactMatter(Left(), None).cut(Image.new("RGB", (4, 4), (9, 8, 7)), CutoutSettings(defringe=False)).report.core_pixels
    8
    """

    def __init__(self, predictor: AlphaPredictor, estimator: ForegroundEstimator | None) -> None:
        self._predictor, self._estimator = predictor, estimator

    def cut(self, image: Image.Image, settings: CutoutSettings) -> Cutout:
        source = self._photograph(image)
        alpha = self._mask(source, settings)
        solid = alpha.point(lambda v: 255 if v >= SOLID else 0)
        coverage = _count(solid) / (source.width * source.height)
        if coverage < settings.min_coverage:
            raise AssetError(f"the mask is empty: {coverage:.2%} of the frame is object", fix="check the photograph, or try another --model")
        core = alpha.point(lambda v: 255 if v == 255 else 0)
        colour = source
        if settings.defringe and self._estimator is not None:
            colour = Image.composite(source, self._same_size(self._estimator.foreground(source, alpha), source).convert("RGB"), core)
        report = self._report(alpha, solid, core, coverage, settings)
        result = colour.copy()
        result.putalpha(alpha)
        self._check_core(result, source, core)
        if settings.crop_margin is not None:
            x0, y0, x1, y1 = alpha.getbbox()      # every visible pixel, soft edges included; `report.box` is the solid subject
            m = settings.crop_margin
            result = result.crop((max(0, x0 - m), max(0, y0 - m), min(source.width, x1 + m), min(source.height, y1 + m)))
        return Cutout(result, report)

    @staticmethod
    def _photograph(image: Image.Image) -> Image.Image:
        """The RGB pixels of the photograph, only when getting them changes no value: a 16-bit, float, CMYK or partly transparent picture is refused, because the
        opaque pixels of the result could not be the photograph's own."""
        if image.mode not in LOSSLESS_MODES:
            raise AssetError(f"a {image.mode} picture cannot be cut out without changing its pixels", fix="export it as an 8-bit RGB JPEG, PNG or TIFF (with its colour profile) first")
        if image.mode in ("RGBA", "LA", "P") or "transparency" in image.info:
            if image.convert("RGBA").getchannel("A").getextrema()[0] < 255:
                raise AssetError("the picture is already partly transparent", fix="give the original photograph without transparency")
        return image.convert("RGB")

    def _mask(self, source: Image.Image, settings: CutoutSettings) -> Image.Image:
        raw = self._same_size(self._predictor.alpha(source), source).convert("L")
        alpha = raw.point(lambda v: 255 if v >= settings.opaque_from else 0 if v <= settings.clear_to else v)
        if settings.erode_px:
            alpha = alpha.filter(ImageFilter.MinFilter(2 * settings.erode_px + 1))
        return alpha

    @staticmethod
    def _same_size(picture: Image.Image, source: Image.Image) -> Image.Image:
        if picture.size != source.size:
            raise AssetError(f"the matting step returned {picture.size}, the photograph is {source.size}", fix="check the matting adapter")
        return picture

    @staticmethod
    def _check_core(result: Image.Image, source: Image.Image, core: Image.Image) -> None:
        changed = Image.composite(ImageChops.difference(result.convert("RGB"), source), Image.new("RGB", source.size), core)
        if changed.getbbox() is not None:
            raise AssetError(f"opaque pixels differ from the photograph in {changed.getbbox()}", fix="never edit the object itself (D-113); report this defect")

    @staticmethod
    def _report(alpha, solid, core, coverage: float, settings: CutoutSettings) -> CutoutReport:
        area = alpha.width * alpha.height
        soft = (area - alpha.histogram()[0] - _count(core)) / area
        parts, edges = _parts(alpha, settings.part_area), _edges(solid)
        checks = ((_count(core) == 0, "no fully opaque pixel: the object may be glass or the mask is weak"),
                  (coverage > settings.max_coverage, f"the mask keeps {coverage:.0%} of the frame: the background may be left"),
                  (parts > 1, f"{parts} separate parts: look for a plinth, a shadow or a cut-off detail"),
                  (bool(edges), f"the subject touches the {', '.join(edges)} edge: a stand or the background may be kept, or the object is cropped"),
                  (soft > settings.max_soft * coverage, "much of the subject is half transparent: haze, glass or a floor shadow"))
        return CutoutReport(_count(core) / area, soft, parts, edges, tuple(text for bad, text in checks if bad), solid.getbbox(), _count(core))
