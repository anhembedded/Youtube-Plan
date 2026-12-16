"""The safe zone of a niche pack as rectangles of the frame (VK-182)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.qa import ReferenceSafeStrips

from ..contracts.zone_provider import ZoneProvider
from ..models.niche_pack import NichePack

__all__ = ["PackZoneProvider"]

ORIENTATIONS = ("portrait", "landscape")


class PackZoneProvider(ZoneProvider):
    """Takes `lint.safe_zone`, else `lint.safe_area`; the numbers are pixels of the reference frame of the theme and are scaled to the frame being drawn. A pack that writes one set of strips
    uses it for both orientations; one that writes `portrait` and `landscape` is read by the shape of the frame, and the orientation it leaves out is an error, never a guess.

    >>> from vidkit.core import Theme
    >>> from vidkit.project.models.niche_pack import LintSettings
    >>> pack = NichePack(name="x", lint=LintSettings(safe_zone={"portrait": {"top": 512, "bottom": 887}}), theme=Theme(reference_width=1920))
    >>> PackZoneProvider().zones(pack, (1080, 1920))
    ((0, 0, 1080, 288), (0, 1421, 1080, 499))
    """

    def zones(self, pack: NichePack, frame: tuple[int, int]) -> tuple[tuple[int, int, int, int], ...]:
        zone = pack.lint.safe_zone or pack.lint.safe_area
        if not zone:
            raise VidkitError("the niche pack has no safe zone to paint", fix="write `lint.safe_zone` (or `lint.safe_area`) in the pack, in pixels of the reference frame")
        width, height = frame
        if set(zone) <= set(ORIENTATIONS):
            shape = "portrait" if height > width else "landscape"
            if shape not in zone:
                raise VidkitError(f"`lint.safe_zone` has no `{shape}` strips for a {width}x{height} frame", fix=f"write `lint.safe_zone.{shape}` in the pack; the numbers are not guessed")
            zone = zone[shape]
        found = ReferenceSafeStrips(pack.theme.reference_width).strips(frame, zone)
        return tuple((round(r.x0), round(r.y0), round(r.x1) - round(r.x0), round(r.y1) - round(r.y0)) for _, r in found)
