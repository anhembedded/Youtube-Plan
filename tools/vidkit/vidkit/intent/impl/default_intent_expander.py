"""Default intent-to-layer expander (D-196, VK-113): pure translation, zero I/O."""
from __future__ import annotations

import copy
import math

from vidkit.core import VidkitError

from ..contracts.framing_policy import FramingPolicy
from ..contracts.intent_expander import IntentExpander
from ..models.intent_keys import PICTURE_INTENT_KEYS
from ..models.intent_models import (
    ExpandedEntry, ExpansionResult, IntentPack, IntentScene,
    PictureMeta, ShotIntent, VideoRegistry,
)

__all__ = [
    "DefaultIntentExpander", "expansion_to_dict",
    "parse_intent_pack", "parse_intent_scene", "parse_video_registry", "resolve_named_transition",
]


def _say(val: object) -> object:
    return val if val == "end" or isinstance(val, (int, float, dict)) else {"say": str(val)}


def _card_layer(lines: tuple[str, ...] | dict, pack_card: dict, span: list, ptr: str, scene: str, file: str) -> dict:
    if isinstance(lines, dict):
        allowed = {"lines", "span", "y", "size", "column", "opacity", "panel"}
        effective = {"span": span, **{k: copy.deepcopy(pack_card[k]) for k in ("y", "size", "column", "opacity", "panel") if k in pack_card}, **copy.deepcopy(lines)}
        items = effective.get("lines")
        valid_lines = isinstance(items, list) and bool(items) and all(isinstance(x, dict) and set(x) <= {"text", "style"} and isinstance(x.get("text"), str) and ("style" not in x or isinstance(x["style"], str)) for x in items)
        valid_span = isinstance(effective["span"], list) and len(effective["span"]) == 2 and all(_camera_moment(v) for v in effective["span"])
        if set(lines) - allowed or not valid_lines or not valid_span or any(k in effective and not _number(effective[k]) for k in ("y", "size", "opacity")) or ("size" in effective and not isinstance(effective["size"], int)) or ("panel" in effective and not isinstance(effective["panel"], bool)) or ("column" in effective and (not isinstance(effective["column"], list) or len(effective["column"]) != 2 or not all(_number(v) for v in effective["column"]))):
            raise VidkitError("invalid card", file=file or None, scene=scene, pointer=ptr, fix="use lines with text/style and valid card layout values")
        if ("y" in effective and not 0 <= effective["y"] <= 1) or ("size" in effective and not 0 < effective["size"] <= 4096) or ("opacity" in effective and not 0 <= effective["opacity"] <= 1) or ("column" in effective and not 0 <= effective["column"][0] < effective["column"][1] <= 1):
            raise VidkitError("card layout is out of range", file=file or None, scene=scene, pointer=ptr, fix="use y and opacity from 0 to 1, a positive size up to 4096 and an ordered column inside the frame")
        return {"fx": "FX-07", **effective}
    styles = pack_card.get("line_styles", ["title", "body"])
    if any(key not in pack_card for key in ("y", "size", "column", "opacity", "panel")) or not isinstance(styles, (list, tuple)) or not styles:
        raise VidkitError("pack.card is incomplete", file=file or None, scene=scene, pointer=ptr, fix="define y, size, column, opacity and panel in pack.card")
    return {
        "fx": "FX-07", "span": span, "y": pack_card["y"], "size": pack_card["size"],
        "column": pack_card["column"], "opacity": pack_card["opacity"], "panel": pack_card["panel"],
        "lines": [{"text": t, "style": styles[min(i, len(styles) - 1)]} for i, t in enumerate(lines)],
    }


def _credit_layer(cid: str | dict, pack_credit: dict, credits: dict, span: list, ptr: str, scene: str, file: str) -> dict:
    overrides = cid if isinstance(cid, dict) else {"id": cid}
    if set(overrides) - {"id", "span", "edge", "panel"} or not isinstance(overrides.get("id"), str):
        raise VidkitError("invalid credit", file=file or None, scene=scene, pointer=ptr, fix="use a credit id or an object with id and optional span, edge, panel")
    raw_span = overrides.get("span")
    if "span" in overrides and (not isinstance(raw_span, (list, tuple)) or len(raw_span) != 2 or not all(_camera_moment(v) for v in raw_span)):
        raise VidkitError("invalid credit span", file=file or None, scene=scene, pointer=f"{ptr}/span", fix="use two scene moments")
    if ("edge" in overrides and (not _number(overrides["edge"]) or overrides["edge"] < 0)) or ("panel" in overrides and not isinstance(overrides["panel"], bool)):
        raise VidkitError("invalid credit edge or panel", file=file or None, scene=scene, pointer=ptr, fix="use a nonnegative edge and a boolean panel")
    cid = overrides["id"]
    if cid not in credits:
        raise VidkitError(
            f"unknown credit {cid!r}", file=file or None, scene=scene or None, pointer=ptr,
            fix=f"add {cid!r} to registry.credits",
        )
    rec = credits[cid]
    pos = pack_credit.get("right", pack_credit) if rec.get("at") == "right" else pack_credit
    if not isinstance(pos, dict) or any(key not in pos for key in ("y", "x", "size")) or any(key not in rec for key in ("category", "badge", "text")):
        raise VidkitError("credit defaults or registry entry are incomplete", file=file or None, scene=scene, pointer=ptr, fix="define x, y and size in pack.credit and category, badge and text in registry.credits")
    return {
        "fx": "FX-19", "category": rec["category"], "badge": rec["badge"],
        **({"country": pack_credit["country"]} if "country" in pack_credit else {}), "text": rec["text"],
        "y": pos["y"], "x": pos["x"], "size": pos["size"], "span": span,
        **{k: copy.deepcopy(overrides[k]) for k in ("span", "edge", "panel") if k in overrides},
    }


def _traces(items: object, places_reg: dict, ptr: str, scene: str, file: str) -> list[dict]:
    """`trace: [{"between": [place, place], "span": [start, end]}]` as straight map tracks between two registry places."""
    out = []
    for k, t in enumerate(items if isinstance(items, list) else []):
        names = t.get("between") if isinstance(t, dict) else None
        if not isinstance(names, list) or len(names) != 2 or any(n not in places_reg for n in names) or "span" not in t:
            raise VidkitError("invalid map trace", file=file or None, scene=scene, pointer=f"{ptr}/trace/{k}", fix='write {"between": [place, place], "span": [start, end]} with both places in registry.places')
        out.append({"points": [list(places_reg[n]) for n in names], "span": copy.deepcopy(t["span"])})
    return out


def _map_layer(m: dict, pack_map: dict, places_reg: dict, regions_reg: dict, span: list, ptr: str, scene: str, file: str) -> dict:
    if any(key not in pack_map for key in ("style", "look", "fill", "tilt", "label_scale", "border_policy", "subtitle_top", "push")):
        raise VidkitError("pack.map is incomplete", file=file or None, scene=scene, pointer=ptr, fix="define the map defaults in pack.map")
    places = []
    for name in m.get("places", []):
        if name not in places_reg:
            raise VidkitError(f"unknown place {name!r}", file=file or None, scene=scene or None, pointer=ptr, fix=f"add {name!r} to registry.places")
        lon, lat = places_reg[name]
        places.append({"name": name, "lon": lon, "lat": lat, "side": "right", "tier": "major"})
    base_layers = list(pack_map.get("base_layers", ["coast", "dashed_borders"]))
    traces = _traces(m.get("trace", []), places_reg, ptr, scene, file)
    map_layers = base_layers + ["places"] + (["tracks"] if m.get("route") or traces else []) + (["zones"] if m.get("zone") else [])
    out = {
        "fx": "FX-08", "style": pack_map["style"], "look": pack_map["look"], "fill": pack_map["fill"],
        "tilt": pack_map["tilt"], "label_scale": pack_map["label_scale"], "border_policy": pack_map["border_policy"],
        "subtitle_top": pack_map["subtitle_top"], "span": copy.deepcopy(m.get("span", span)), "window": m["window"], "places": places,
        "push": pack_map["push"], "fig": pack_map.get("fig", ""), "footer": m.get("footer", ""),
        "map": {"layers": map_layers, "names": list(m.get("places", []))},
        **{k: pack_map[k] for k in ("land_dataset", "border_dataset") if k in pack_map},
        **({"region_datasets": list(regions_reg["datasets"])} if regions_reg.get("datasets") else {}),
        **({"region_styles": regions_reg["styles"]} if regions_reg.get("styles") else {}),
    }
    if "descend_from" in m:
        out["descend_from"] = list(m["descend_from"])
    if traces:
        out["tracks"] = traces
    if m.get("route"):
        a, b = (list(places_reg[n]) for n in m["route"])
        out["tracks"] = [{"points": [a, b], "kind": "arc", "label": "", "bend": pack_map.get("route_bend", -0.25)}]
        out["route_span"] = list(pack_map.get("route_span", [0.4, 3.8]))
    if m.get("zone"):
        z = m["zone"]
        lon, lat = places_reg[z["at"]]
        colour = regions_reg.get("styles", {}).get(z["at"], {}).get("colour", [192, 57, 43])
        out["zones"] = [{"lon": lon, "lat": lat, "radius_km": z["km"], "label": z["label"], "colour": colour, "start": pack_map.get("route_span", [0.4])[0]}]
    return out


def _number(value: object) -> bool:
    try:
        return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)
    except OverflowError:
        return False


def _camera_moment(value: object) -> bool:
    return (_number(value) or value == "end" or isinstance(value, dict) and isinstance(value.get("say"), str) and any(c.isalnum() for c in value["say"])
            and ("plus" not in value or _number(value["plus"])) and ("end" not in value or isinstance(value["end"], bool)))


def _picture_camera(p: dict, pid: str, meta: PictureMeta, pack: IntentPack, framing: FramingPolicy, ptr: str, scene: str, file: str) -> dict:
    at = ptr
    if set(p) - set(PICTURE_INTENT_KEYS):
        raise VidkitError("unknown picture camera keys", file=file or None, scene=scene, pointer=at, fix="use only documented picture keys")
    if ("backdrop" in p and not (isinstance(p["backdrop"], list) and len(p["backdrop"]) == 3 and all(isinstance(c, int) and not isinstance(c, bool) and 0 <= c <= 255 for c in p["backdrop"]))) or ("source" in p and not isinstance(p["source"], str)):
        raise VidkitError("invalid picture backdrop or source", file=file or None, scene=scene, pointer=at, fix="write backdrop as [R, G, B] with integers 0..255 and source as text")
    if "frame" in p and (not isinstance(p["frame"], (list, tuple)) or len(p["frame"]) != 4 or not all(_number(n) for n in p["frame"]) or min(p["frame"][2:]) <= 0 or "move" in p):
        raise VidkitError("invalid picture frame", file=file or None, scene=scene, pointer=f"{at}/frame", fix="write four numbers [x, y, from_width, to_width] with positive widths")
    if "keys" not in p and "frame" not in p and not isinstance(p.get("move"), str):
        raise VidkitError("picture needs keys, frame or move", file=file or None, scene=scene, pointer=at, fix="add keys, frame or a named move")
    if p.get("units") == "ratio" and "move" in p:
        raise VidkitError("ratio camera cannot use a named move yet", file=file or None, scene=scene, pointer=f"{at}/move", fix="use frame or keys with ratio units, or keep pixel units")
    if "keys" in p:
        keys = p["keys"]
        valid = isinstance(keys, list) and bool(keys) and all(isinstance(k, dict) and set(k) == {"t", "x", "y", "w"} and all(_number(k[n]) for n in ("x", "y", "w")) and k["w"] > 0 and _camera_moment(k["t"]) for k in keys)
        if not valid or "frame" in p or "move" in p:
            raise VidkitError("picture.keys must be a nonempty list of camera keys and cannot be combined with frame or move", file=file or None, scene=scene, pointer=f"{at}/keys", fix="write keys with t, x, y and w only")
        result = {"picture": pid, "keys": copy.deepcopy(keys)}
    else:
        x, y, w0, w1 = tuple(p["frame"]) if "frame" in p else framing.frame(meta, p["move"], p.get("focus"), pack, at, scene, file)
        result = {"picture": pid, "keys": [{"t": 0.0, "x": float(x), "y": float(y), "w": float(w0)}, {"t": "end", "x": float(x), "y": float(y), "w": float(w1)}]}
    for key, valid in (("ease", p.get("ease") in ("smooth", "linear", "curve")), ("through", _number(p.get("through"))), ("units", p.get("units") in ("px", "ratio"))):
        if key in p and not valid:
            raise VidkitError(f"invalid camera {key}", file=file or None, scene=scene, pointer=f"{at}/{key}", fix="use smooth, linear or curve for ease; seconds for through; px or ratio for units")
    result.update({k: p[k] for k in ("ease", "through", "units") if k in p})
    if result.get("units") == "ratio" and result.get("ease") == "curve":
        raise VidkitError("curve cannot be combined with ratio camera units yet", file=file or None, scene=scene, pointer=f"{at}/ease", fix="use smooth or linear, or keep pixel units")
    if result.get("units") == "ratio" and any(not 0 < k["w"] <= 4 for k in result["keys"]):
        raise VidkitError("ratio camera width must be above 0 and at most 4", file=file or None, scene=scene, pointer=f"{at}/keys", fix="set each width to at most four times the picture width")
    return result


def _picture_layers(shot: ShotIntent, idx: int, span: list, scene_name: str, pack: IntentPack,
                    pics_reg: dict, framing: FramingPolicy, ptr: str, file: str) -> tuple[list[dict], dict[str, dict], list[ExpandedEntry]]:
    layers, cams, entries = [], {}, []
    if shot.picture is not None:
        p = dict(shot.picture)
        pid = p["id"]
        if pid not in pics_reg:
            raise VidkitError(f"unknown picture {pid!r}", file=file or None, scene=scene_name, pointer=f"{ptr}/picture/id", fix=f"register {pid!r} in registry.pictures")
        cam = f"{scene_name}_s{idx + 1}"
        cams[cam] = _picture_camera(p, pid, pics_reg[pid], pack, framing, f"{ptr}/picture", scene_name, file)
        layer = {"fx": "FX-02", "camera": cam, "picture": pid, "span": span}
        pack_pic = dict(pack.picture_defaults)
        if "backdrop" in p:
            layer["backdrop"] = list(p["backdrop"])
        elif shot.over is None and "backdrop" in pack_pic:
            layer["backdrop"] = pack_pic["backdrop"]
        if "source" in p:
            layer["source"] = p["source"]
        layers.append(layer)
        entries.append(ExpandedEntry(len(layers) - 1, "FX-02", "shot+pack+registry", f"picture {pid} -> {cam}"))
    if isinstance(shot.over, str):
        cam = f"{scene_name}_s{idx + 1}_over"
        cams[cam] = {"picture": shot.over, "keys": [{"t": 0.0, "x": 960.0, "y": 540.0, "w": 1920.0}, {"t": "end", "x": 960.0, "y": 540.0, "w": 1920.0}]}
        layers.append({"fx": "FX-02", "camera": cam, "picture": shot.over, "span": span, "transparent": dict(pack.over_defaults).get("transparent", True)})
        entries.append(ExpandedEntry(len(layers) - 1, "FX-02", "shot+pack", f"over {shot.over}"))
    elif shot.over is not None:
        if not isinstance(shot.over, list) or not shot.over or not all(isinstance(p, dict) and isinstance(p.get("id"), str) for p in shot.over):
            raise VidkitError("over must be a picture id or nonempty list of picture objects", file=file or None, scene=scene_name, pointer=f"{ptr}/over", fix="write an id or a list of objects with id and camera keys")
        for n, p in enumerate(shot.over):
            pid, cam = p["id"], f"{scene_name}_s{idx + 1}_over{n + 1}"
            if pid not in pics_reg:
                raise VidkitError(f"unknown picture {pid!r}", file=file or None, scene=scene_name, pointer=f"{ptr}/over/{n}/id", fix="add the picture to registry.pictures")
            cams[cam] = _picture_camera(p, pid, pics_reg[pid], pack, framing, f"{ptr}/over/{n}", scene_name, file)
            layers.append({"fx": "FX-02", "camera": cam, "picture": pid, "span": span, "transparent": True})
            entries.append(ExpandedEntry(len(layers) - 1, "FX-02", "shot+registry", f"over {pid}"))
    return layers, cams, entries


def _expand_shot(shot: ShotIntent, idx: int, span: list, scene_name: str,
                 pack: IntentPack, reg_maps: tuple[dict, dict, dict, dict],
                 framing: FramingPolicy, file: str) -> tuple[list[dict], dict[str, dict], list[ExpandedEntry]]:
    places_reg, credits_reg, pics_reg, regions_reg = reg_maps
    pack_clip, moods = dict(pack.clip_defaults), {k: dict(v) for k, v in pack.moods}
    layers, cams, entries = [], {}, []
    ptr = f"/scenes/{scene_name}/shots/{idx}"
    if shot.map_data is not None:
        layers.append(_map_layer(dict(shot.map_data), dict(pack.map_defaults), places_reg, regions_reg, span, f"{ptr}/map", scene_name, file))
        entries.append(ExpandedEntry(len(layers) - 1, "FX-08", "shot+pack+registry", "map"))
    if shot.clip is not None:
        c = dict(shot.clip)
        layers.append({"fx": "FX-17", "clip": c["id"], "from": c["from"], "speed": pack_clip.get("speed", 1.0), "fit": pack_clip.get("fit", "cover"), "push": pack_clip.get("push", 0.0), "span": span})
        entries.append(ExpandedEntry(len(layers) - 1, "FX-17", "shot+pack", f"clip {c['id']}"))
    p_layers, p_cams, p_entries = _picture_layers(shot, idx, span, scene_name, pack, pics_reg, framing, ptr, file)
    base = len(layers)
    layers.extend(p_layers); cams.update(p_cams)
    entries.extend(ExpandedEntry(base + e.layer_index, e.fx, e.source_kind, e.detail) for e in p_entries)
    if shot.mood is not None:
        if shot.mood not in moods:
            raise VidkitError(f"unknown mood {shot.mood!r}", file=file or None, scene=scene_name, pointer=f"{ptr}/mood", fix=f"define {shot.mood!r} under pack.moods")
        layers.append({"fx": "FX-26", "span": span, **moods[shot.mood]})
        entries.append(ExpandedEntry(len(layers) - 1, "FX-26", "shot+pack", f"mood {shot.mood}"))
    if shot.card is not None:
        layers.append(_card_layer(shot.card, dict(pack.card), span, f"{ptr}/card", scene_name, file))
        entries.append(ExpandedEntry(len(layers) - 1, "FX-07", "shot+pack", "card"))
    if shot.credit is not None:
        layers.append(_credit_layer(shot.credit, dict(pack.credit), credits_reg, span, f"{ptr}/credit", scene_name, file))
        entries.append(ExpandedEntry(len(layers) - 1, "FX-19", "shot+pack+registry", f"credit {shot.credit}"))
    _comic_layers(shot, span, ptr, scene_name, file, layers, entries)
    return layers, cams, entries


def _comic_layers(shot: ShotIntent, span: list, ptr: str, scene_name: str, file: str,
                  layers: list[dict], entries: list[ExpandedEntry]) -> None:
    """Pass the shot's `comic` layer objects through, each defaulting to the shot span (VK-156..161)."""
    if shot.comic is None:
        return
    items = shot.comic
    if not isinstance(items, tuple) or not items:
        raise VidkitError("comic must be a nonempty list of layer objects", file=file or None, scene=scene_name, pointer=f"{ptr}/comic", fix="write a list of objects such as {\"fx\": \"comic-panel\", \"picture\": \"VA-01\"}")
    for n, item in enumerate(items):
        if not isinstance(item, dict) or not isinstance(item.get("fx"), str):
            raise VidkitError("comic entry must be an object with an fx word", file=file or None, scene=scene_name, pointer=f"{ptr}/comic/{n}", fix="add \"fx\" such as comic-panel, comic-bubble or comic-fx")
        layers.append({"span": span, **item})
        entries.append(ExpandedEntry(len(layers) - 1, item["fx"], "shot", "comic"))


class DefaultIntentExpander(IntentExpander):
    """Expands `IntentScene` shots into low-level `cameras` and `layers` dicts.

    >>> exp = DefaultIntentExpander()
    >>> sc = IntentScene("SC-1", (ShotIntent("end", mood="night"),))
    >>> pk = IntentPack("T", moods=(("night", (("strength", 0.5),)),))
    >>> dict(exp.expand(sc, pk, VideoRegistry()).scene_items)["layers"][0]["fx"]
    'FX-26'
    """

    def __init__(self, framing: FramingPolicy | None = None) -> None:
        self._framing = framing

    def expand(self, scene: IntentScene, pack: IntentPack, registry: VideoRegistry, file: str = "") -> ExpansionResult:
        """Expand intent shots into low-level layers, cameras, and an expansion report."""
        from .subject_framing_policy import SubjectFramingPolicy
        framing = self._framing or SubjectFramingPolicy()
        reg_maps = (
            dict(registry.places),
            {k: dict(v) for k, v in registry.credits},
            {p.picture_id: p for p in registry.pictures},
            {"datasets": list(registry.region_datasets), "styles": {k: dict(v) for k, v in registry.region_styles}},
        )
        layers, cameras, report, start = [], {}, [], 0.0
        for idx, shot in enumerate(scene.shots):
            end = _say(shot.until)
            s_layers, s_cams, s_entries = _expand_shot(shot, idx, [start, end], scene.name, pack, reg_maps, framing, file)
            base = len(layers)
            layers.extend(s_layers)
            cameras.update(s_cams)
            for e in s_entries:
                report.append(ExpandedEntry(base + e.layer_index, e.fx, e.source_kind, e.detail))
            start = end
        raw = dict(scene.raw)
        raw.update({"name": scene.name, "cameras": cameras, "layers": layers})
        return ExpansionResult(tuple(raw.items()), tuple(report))


def expansion_to_dict(result: ExpansionResult) -> dict:
    """Convert `ExpansionResult.scene_items` into a plain dict for `SceneFileReader`.

    >>> expansion_to_dict(ExpansionResult((("name", "SC-1"),), ()))
    {'name': 'SC-1'}
    """
    return dict(result.scene_items)


def parse_intent_pack(raw: dict, name: str = "pack") -> IntentPack:
    """Parse a JSON pack dictionary into an immutable `IntentPack`.

    >>> parse_intent_pack({"moods": {"night": {"strength": 0.4}}}, "AMN-13").name
    'AMN-13'
    """
    moods = tuple((k, tuple(v.items())) for k, v in raw.get("moods", {}).items())
    moves = tuple((k, tuple(v.items())) for k, v in raw.get("moves", {}).items())
    return IntentPack(
        name=raw.get("name", name),
        aspect=tuple(raw.get("aspect", (16, 9))),
        card=tuple(raw.get("card", {}).items()),
        credit=tuple(raw.get("credit", {}).items()),
        map_defaults=tuple(raw.get("map", {}).items()),
        clip_defaults=tuple(raw.get("clip", {}).items()),
        picture_defaults=tuple(raw.get("picture", {}).items()),
        over_defaults=tuple(raw.get("over", {}).items()),
        moods=moods,
        moves=moves,
    )


def parse_video_registry(raw: dict) -> VideoRegistry:
    """Parse a JSON video registry dictionary into an immutable `VideoRegistry`.

    >>> parse_video_registry({"places": {"Saigon": [106.66, 10.78]}}).places[0][0]
    'Saigon'
    """
    places = tuple((k, (float(v[0]), float(v[1]))) for k, v in raw.get("places", {}).items())
    credits = tuple((k, tuple(v.items())) for k, v in raw.get("credits", {}).items())
    pics = tuple(
        PictureMeta(pid, (int(m["size"][0]), int(m["size"][1])), tuple((sk, tuple(int(c) for c in sv)) for sk, sv in m.get("subjects", {}).items()))
        for pid, m in raw.get("pictures", {}).items()
    )
    reg = raw.get("regions", {})
    r_styles = tuple((k, tuple(v.items())) for k, v in reg.get("styles", {}).items())
    return VideoRegistry(places, credits, pics, tuple(reg.get("datasets", ())), r_styles)


def parse_intent_scene(raw: dict) -> IntentScene:
    """Parse a JSON scene dict containing `shots` into an immutable `IntentScene`.

    >>> parse_intent_scene({"name": "SC-1", "shots": [{"until": "end"}]}).name
    'SC-1'
    """
    shots = tuple(
        ShotIntent(
            until=s["until"],
            picture=tuple(s["picture"].items()) if "picture" in s else None,
            over=s.get("over"),
            mood=s.get("mood"),
            clip=tuple(s["clip"].items()) if "clip" in s else None,
            map_data=tuple(s["map"].items()) if "map" in s else None,
            card=(dict(s["card"]) if isinstance(s["card"], dict) else tuple(s["card"])) if "card" in s else None,
            credit=s.get("credit"),
            transition=s.get("transition"),
            comic=tuple(s["comic"]) if isinstance(s.get("comic"), list) else s.get("comic"),
        )
        for s in raw.get("shots", [])
    )
    keep = tuple((k, v) for k, v in raw.items() if k not in ("name", "shots"))
    return IntentScene(raw["name"], shots, keep)


def resolve_named_transition(name: str, transitions: dict[str, dict],
                             pointer: str = "", scene: str = "", file: str = "") -> dict:
    """Resolve a named transition from niche pack `transitions` with `difflib` fix on typo (VK-126).

    >>> resolve_named_transition("dissolve", {"dissolve": {"kind": "crossfade", "seconds": 0.4}})["kind"]
    'crossfade'
    """
    import difflib
    if name in transitions:
        if not isinstance(transitions[name], dict):
            raise VidkitError(f"transition {name!r} must be an object", file=file or None, scene=scene or None, pointer=pointer or None, fix="define the transition as an object")
        return dict(transitions[name])
    near = difflib.get_close_matches(name, list(transitions), n=1, cutoff=0.5)
    fix = f"use {near[0]!r}" if near else f"choose one of {sorted(transitions) or ['dissolve']}"
    raise VidkitError(f"unknown transition {name!r}", file=file or None, scene=scene or None, pointer=pointer or None, fix=fix)
