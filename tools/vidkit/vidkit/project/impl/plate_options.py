"""The keys of an FX-08 map plate entry that are read as written: tracks, zones, a filled or descending map, a look (VK-72, EPIC-018H)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import DarkMapStyle, GlassMapStyle, MapStyle, PaperMapStyle, VellumMapStyle

from ..models.scene_model import JourneyLayerSpec
from ..models.video_build import SceneScope

__all__ = ["map_style_named", "plate_options"]

LOOKS = ("paper", "dark", "glass", "vellum")


def map_style_named(name: str) -> MapStyle:
    """The map style of a look name (`paper`, `dark`, `glass` or `vellum`).

    >>> type(map_style_named("glass")).__name__
    'GlassMapStyle'
    """
    if name not in LOOKS:
        raise VidkitError(f"unknown map look {name!r}", fix="use 'paper', 'dark', 'glass' or 'vellum'")
    return {"paper": PaperMapStyle, "dark": DarkMapStyle, "glass": GlassMapStyle, "vellum": VellumMapStyle}[name]()


def _check_seq(val: object, key: str, scene: str, elem_type: type | None = None) -> tuple:
    if isinstance(val, (str, bytes)) or not hasattr(val, "__iter__"):
        raise VidkitError(f"FX-08 {key} must be a list", scene=scene, fix=f"give {key} as a JSON array")
    items = tuple(val)
    if elem_type is not None and any(not isinstance(item, elem_type) for item in items):
        raise VidkitError(f"FX-08 {key} contains an invalid entry", scene=scene, fix=f"check items in {key}")
    return items


def _timed_seq(e: dict, key: str, scope: SceneScope, sc: str) -> tuple:
    return tuple({**item, **{k: scope.at(item[k]) for k in ("start", "until") if k in item}} for item in _check_seq(e[key], key, sc, dict))


def plate_options(spec: JourneyLayerSpec, scope: SceneScope, default_style: MapStyle | None) -> dict:
    """The `MapPlate` arguments an entry sets through `look`, `tracks`, `zones`, `fill`, `descend_from`, `label_scale`, `subtitle_top`, `legend` and `tilt`;
    the style is the entry's own `look` or `default_style` (the style of the theme).

    >>> plate_options(JourneyLayerSpec("FX-08", extra={"fill": True}), None, None)["fill"]
    True
    """
    e, out, sc = spec.extra, {"style": default_style}, (scope.name if scope is not None else "")
    if "look" in e:
        if str(e["look"]) not in LOOKS:
            raise VidkitError(f"unknown map look {e['look']!r}", scene=sc, fix="use 'paper', 'dark', 'glass' or 'vellum'")
        out["style"] = map_style_named(str(e["look"]))
    for key in ("tracks",):
        if key in e:
            out[key] = _check_seq(e[key], key, sc)
    for key in ("zones", "regions"):
        if key in e:
            out[key] = _timed_seq(e, key, scope, sc)
    if "legend" in e:
        out["legend"] = _check_seq(e["legend"], "legend", sc, dict)
    if "region_datasets" in e:
        out["region_datasets"] = tuple(str(d) for d in _check_seq(e["region_datasets"], "region_datasets", sc, str))
    if "region_styles" in e:
        rs = e["region_styles"]
        if not isinstance(rs, dict) or any(not isinstance(v, dict) for v in rs.values()):
            raise VidkitError("FX-08 region_styles must map names to objects", scene=sc, fix="use {'Province': {'colour': ...}}")
        out["region_styles"] = {str(k): {**v, **{ak: scope.at(v[ak]) for ak in ("start", "until") if ak in v}} for k, v in rs.items()}
    for key in ("region_name_prop", "land_dataset", "border_dataset"):
        if key in e:
            if not isinstance(e[key], str):
                raise VidkitError(f"FX-08 {key} must be text", scene=sc, fix=f"provide a string for {key}")
            out[key] = e[key]
    for key, cast in (("descend_from", float), ("border_colour", int)):
        if key in e:
            out[key] = tuple(cast(v) for v in _check_seq(e[key], key, sc))
    for key, cast in (("fill", bool), ("tilt", bool), ("label_scale", float), ("subtitle_top", float), ("border_width", float)):
        if key in e:
            out[key] = cast(e[key])
    return out
