"""Turns a placed timeline into the `TimelineView` of the BP-08 rules (VK-178)."""
from __future__ import annotations

from vidkit.qa import BedShot, JoinUse, OverlayShot, PictureShot, TimelineView
from vidkit.timeline import EditClip, EditTimeline, PlacedClip

from ..contracts.timeline_lint import OriginResolver, TimelineViewBuilder
from .fx_names import canonical_fx

__all__ = ["StandardTimelineViewBuilder"]

_FOOTAGE, _PICTURE = "FX-17", "FX-01"       # the effects that carry a plate: the footage clip and the picture (`micro-push`)
_DZ, _TRANSPARENT = 0.03, False             # what the picture effect does when the overlay writes neither key (the defaults of the effect, `fx_keys_core`)


class StandardTimelineViewBuilder(TimelineViewBuilder):
    """Reads the clips of the `video`, `overlay` and `bgm` tracks as the numbers the BP-08 rules need; a clip with no plate is left out.

    >>> StandardTimelineViewBuilder.build.__name__
    'build'
    """

    def build(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], sizes: dict[str, tuple[int, int]], frame: tuple[int, int], file: str, origins: OriginResolver) -> TimelineView:
        seconds = {p.clip: (p.start, p.end) for p in placed}
        files = dict(spec.clips_table)
        pictures, overlays, joins, beds = [], [], [], []
        for track in spec.tracks:
            for c in (c for c in track.clips if c.id in seconds):
                if track.kind == "video":
                    pictures.extend(self._shot(spec, c, seconds[c.id], files, sizes, frame, origins))
                    joins.extend(self._join(c))
                elif track.kind == "overlay":
                    overlays.extend(self._overlay(c, seconds[c.id]))
                elif track.kind == "bgm":
                    beds.append(BedShot(c.id, *seconds[c.id], c.below_voice_db, c.pointer))
        return TimelineView(file, frame[1] > frame[0], tuple(pictures), tuple(overlays), tuple(joins), tuple(beds))

    @staticmethod
    def _plate(c: EditClip) -> str | None:
        layer = c.layer_dict()
        fx = canonical_fx(layer.get("fx"))
        return c.picture or (layer.get("clip") if fx == _FOOTAGE else layer.get("picture") if fx == _PICTURE else None)

    def _shot(self, spec, c: EditClip, span, files, sizes, frame, origins: OriginResolver) -> list[PictureShot]:
        plate = self._plate(c)
        if plate is None:
            return []
        picture = spec.picture(plate)
        origin = origins.resolve(plate, files.get(plate) or (picture.file if picture else None))
        loss = start = end = None
        if c.picture is not None:
            start = (c.frame.zoom if c.frame and c.frame.zoom is not None else 1.0)
            end = c.move.zoom if c.move and c.move.zoom is not None else start
            loss = self._crop_loss(sizes.get(plate), frame)
        return [PictureShot(c.id, span[0], span[1], plate, origin, loss, start, end, c.pointer)]

    @staticmethod
    def _crop_loss(size: tuple[int, int] | None, frame: tuple[int, int]) -> float | None:
        """The share of the picture a `cover` fit cuts away: 0 when the shapes match, 0.5 when one is twice as wide as the other.

        >>> StandardTimelineViewBuilder._crop_loss((1000, 1000), (500, 1000))
        0.5
        """
        if not size or min(size) <= 0 or min(frame) <= 0:
            return None
        ratio = (size[0] / size[1]) / (frame[0] / frame[1])
        return 1.0 - min(ratio, 1.0 / ratio)

    @staticmethod
    def _join(c: EditClip) -> list[JoinUse]:
        t = c.transition
        if t is None:
            return []
        fx, seconds = (canonical_fx(t[0]), float(t[1])) if isinstance(t, tuple) else (str(t), 0.0)
        return [JoinUse(c.id, str(fx), seconds, c.pointer)]

    @staticmethod
    def _overlay(c: EditClip, span) -> list[OverlayShot]:
        layer = c.layer_dict()
        if canonical_fx(layer.get("fx")) != _PICTURE:
            return []
        return [OverlayShot(c.id, span[0], span[1], layer.get("picture"), float(layer.get("dz", _DZ)), bool(layer.get("transparent", _TRANSPARENT)), c.pointer)]
