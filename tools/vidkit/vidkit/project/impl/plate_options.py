"""The keys of an FX-08 map plate entry that are read as written: tracks, zones, a filled or descending map, a look (VK-72, EPIC-018H)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import DarkMapStyle, GlassMapStyle, MapStyle, PaperMapStyle

from ..models.scene_model import JourneyLayerSpec
from ..models.video_build import SceneScope

__all__ = ["map_style_named", "plate_options"]

LOOKS = ("paper", "dark", "glass")


def map_style_named(name: str) -> MapStyle:
    """The map style of a look name (`paper`, `dark` or `glass`).

    >>> type(map_style_named("glass")).__name__
    'GlassMapStyle'
    """
    if name not in LOOKS:
        raise VidkitError(f"unknown map look {name!r}", fix="use 'paper', 'dark' or 'glass'")
    return {"paper": PaperMapStyle, "dark": DarkMapStyle, "glass": GlassMapStyle}[name]()


def plate_options(spec: JourneyLayerSpec, scope: SceneScope, default_style: MapStyle | None) -> dict:
    """The `MapPlate` arguments an entry sets through `look`, `tracks`, `zones`, `fill`, `descend_from`, `label_scale`, `subtitle_top` and `tilt`; the style is the entry's
    own `look` or `default_style` (the style of the theme).

    >>> plate_options(JourneyLayerSpec("FX-08", extra={"fill": True}), None, None)["fill"]
    True
    """
    e, out = spec.extra, {"style": default_style}
    if "look" in e:
        if str(e["look"]) not in LOOKS:
            raise VidkitError(f"unknown map look {e['look']!r}", scene=scope.name, fix="use 'paper', 'dark' or 'glass'")
        out["style"] = map_style_named(str(e["look"]))
    if "tracks" in e:
        out["tracks"] = tuple(e["tracks"])
    if "zones" in e:
        out["zones"] = tuple({**zone, **{key: scope.at(zone[key]) for key in ("start", "until") if key in zone}} for zone in e["zones"])
    if "descend_from" in e:
        out["descend_from"] = tuple(float(v) for v in e["descend_from"])
    if "border_colour" in e:
        out["border_colour"] = tuple(int(v) for v in e["border_colour"])
    for key, cast in (("fill", bool), ("tilt", bool), ("label_scale", float), ("subtitle_top", float), ("border_width", float)):
        if key in e:
            out[key] = cast(e[key])
    return out
