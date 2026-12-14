"""Project-level wiring from intent scenes in scenes.json to SceneFileReader (D-196, VK-113)."""
from __future__ import annotations

import difflib

from vidkit.core import PillowBlender, VidkitError
from vidkit.intent import (
    CLIP_INTENT_KEYS, DefaultIntentExpander, DefaultTemplateExpander, INTENT_SCENE_KEYS,
    MAP_INTENT_KEYS, PICTURE_INTENT_KEYS, SHOT_KEYS,
    expansion_to_dict, parse_intent_pack, parse_intent_scene, parse_video_registry, resolve_named_transition,
)
from vidkit.core import StandardEasingResolver
from vidkit.fx import DepthLayer
from vidkit.scene import AnimatedLayer, ComposedMotion, KeyframeLayerMotion, Layer, MaskedLayer, ParentLink, ParentRegistry, named_motion_keys

from .fx_names import canonical_fx
from .scene_key_checker import is_moment
from .envelope_motion import react_motion
from .track_motion import track_motion
from ..models.scene_model import BaseLayerSpec, Diagnostic

__all__ = ["resolve_pack_defaults", "expand_intent_scenes", "resolve_easings", "resolve_looks", "wrap_layer_ai_first"]


def _check_intent_keys(obj: dict, allowed: tuple[str, ...], file: str, scene: str, ptr: str, diags: list[Diagnostic]) -> None:
    for key in obj:
        if key not in allowed:
            near = difflib.get_close_matches(key, allowed, n=1, cutoff=0.6)
            fix = f"rename to '{near[0]}'" if near else f"use one of {', '.join(allowed)}"
            diags.append(Diagnostic("warning", file, scene, None, f"{ptr}/{key}", f"unknown intent key '{key}'", fix))


def _check_shot(shot: object, idx: int, file: str, scene: str, diags: list[Diagnostic]) -> None:
    if not isinstance(shot, dict):
        diags.append(Diagnostic("error", file, scene, None, f"/scenes/{scene}/shots/{idx}", "shot must be an object", "write {\"until\": ..., ...}"))
        return
    ptr = f"/scenes/{scene}/shots/{idx}"
    _check_intent_keys(shot, SHOT_KEYS, file, scene, ptr, diags)
    if "until" not in shot:
        diags.append(Diagnostic("error", file, scene, None, f"{ptr}/until", "shot is missing 'until'", "add 'until': 'end' or {\"say\": \"...\"}"))
    for key, allowed in (("picture", PICTURE_INTENT_KEYS), ("map", MAP_INTENT_KEYS), ("clip", CLIP_INTENT_KEYS)):
        if key in shot and isinstance(shot[key], dict):
            _check_intent_keys(shot[key], allowed, file, scene, f"{ptr}/{key}", diags)


def resolve_easings(scenes: object, easings: object) -> None:
    """Replace an `ease` alias on a raw keyframe by its definition from `pack.easings` (VK-130); other names are left for the resolver."""
    table = easings if isinstance(easings, dict) else {}
    if not table or not isinstance(scenes, list):
        return
    for sc in scenes:
        for layer in sc.get("layers", []) if isinstance(sc, dict) and isinstance(sc.get("layers"), list) else []:
            for key in layer.get("keys", []) if isinstance(layer, dict) and isinstance(layer.get("keys"), list) else []:
                if isinstance(key, dict) and isinstance(key.get("ease"), str) and key["ease"] in table:
                    key["ease"] = str(table[key["ease"]])


def resolve_looks(scenes: object, looks: object, file: str, diags: list[Diagnostic]) -> None:
    """Replace `look: <name>` on `adjust` layers by the numbers of `pack.looks[name]` (VK-129); an unknown name becomes an error with the known names."""
    if not isinstance(scenes, list):
        return
    table = looks if isinstance(looks, dict) else {}
    for sc in scenes:
        for ei, layer in enumerate(sc.get("layers", []) if isinstance(sc, dict) and isinstance(sc.get("layers"), list) else []):
            if not (isinstance(layer, dict) and layer.get("fx") == "adjust" and isinstance(layer.get("look"), str)):
                continue
            name = layer["look"]
            if name not in table or not isinstance(table[name], dict):
                near = difflib.get_close_matches(name, list(table), n=1, cutoff=0.5)
                fix = f"use `{near[0]}`" if near else "define it under `looks` in the niche `pack.json`"
                diags.append(Diagnostic("error", file, str(sc.get("name", "")), ei, "look", f"unknown look {name!r} (known: {', '.join(sorted(table)) or 'none'})", fix))
                continue
            layer.pop("look")
            for k, v in table[name].items():
                layer.setdefault(k, v)


def resolve_particle_presets(scenes: object, presets: object) -> None:
    """Copy the numbers of `pack.particle_presets[name]` onto a `particles` layer as `preset_def` (VK-133); a name the pack lacks is left for the built-in table."""
    table = presets if isinstance(presets, dict) else {}
    for sc in scenes if isinstance(scenes, list) else ():
        for layer in sc.get("layers", []) if isinstance(sc, dict) and isinstance(sc.get("layers"), list) else []:
            if isinstance(layer, dict) and layer.get("fx") == "particles" and isinstance(table.get(layer.get("preset")), dict):
                layer.setdefault("preset_def", table[layer["preset"]])


def _walk_layers(scenes: object):
    """Every layer dict of every scene, the layers inside a `group` included."""
    def inside(layers):
        for layer in layers if isinstance(layers, list) else ():
            if isinstance(layer, dict):
                yield layer
                yield from inside(layer.get("layers"))
    for sc in scenes if isinstance(scenes, list) else ():
        yield from inside(sc.get("layers") if isinstance(sc, dict) else None)


def resolve_pack_defaults(scenes: object, defaults: object) -> None:
    """Fill what a layer leaves out from `pack.defaults` (D-196 principle 2, VK-144, VK-154): `fx.<name or code>.<key>` for any effect, `effect.strength`, `effect_params.<name>` (for the named light effects), `react.amount` and `react.property`, `depth.blur_max` and `depth.focus_depth`. A key the layer writes always wins."""
    table = defaults if isinstance(defaults, dict) else {}
    params = table.get("effect_params") if isinstance(table.get("effect_params"), dict) else {}
    per_fx: dict[object, dict] = {}
    if isinstance(table.get("fx"), dict):
        for name, values in table["fx"].items():
            if isinstance(values, dict):
                key = canonical_fx(name)
                per_fx.setdefault(key, {}).update(values)
    for layer in _walk_layers(scenes):
        effect = layer.get("fx")
        key = canonical_fx(effect) if isinstance(effect, str) else None
        for k, v in per_fx.get(key, {}).items():      # whatever any effect leaves out, by name or code (VK-154)
            layer.setdefault(k, v)
        if layer.get("fx") == "effect":
            for k in ("strength",):
                if isinstance(table.get("effect"), dict) and k in table["effect"]:
                    layer.setdefault(k, table["effect"][k])
            if isinstance(layer.get("effects"), list):
                layer["effects"] = [_with_params(e, params) for e in layer["effects"]]
        if isinstance(layer.get("react"), dict) and isinstance(table.get("react"), dict):
            for k in ("amount", "property"):
                if k in table["react"]:
                    layer["react"].setdefault(k, table["react"][k])
        if ("depth" in layer or "tilt_deg" in layer) and isinstance(table.get("depth"), dict):
            for k in ("blur_max", "focus_depth"):
                if k in table["depth"]:
                    layer.setdefault(k, table["depth"][k])


def _with_params(entry: object, params: dict) -> object:
    """A named light effect with the pack's numbers under it; the layer's own numbers win."""
    name = entry if isinstance(entry, str) else entry.get("name") if isinstance(entry, dict) else None
    if not isinstance(name, str) or not isinstance(params.get(name), dict):
        return entry
    return {**params[name], **({"name": name} if isinstance(entry, str) else entry)}


def _registry_with_subjects(data: dict) -> dict:
    """Return the raw registry with the top-level `subjects` boxes merged into its pictures."""
    reg_raw = dict(data.get("registry", {})) if isinstance(data.get("registry"), dict) else {}
    if "subjects" in data and isinstance(data["subjects"], dict):
        pics = dict(reg_raw.get("pictures", {}))
        for pid, boxes in data["subjects"].items():
            if pid in pics and "subjects" not in pics[pid] and isinstance(boxes, dict):
                pics[pid] = {**pics[pid], "subjects": boxes}
        reg_raw["pictures"] = pics
    return reg_raw


def _expand_one(expander, scene, pack, registry, file: str, origins: tuple, idx: int, name: str, written: bool = False):
    """Expand one scene; an error inside `shots` points at the exact key when the scene is written as it is (not from a template or a `$lang` choice), else at the scene."""
    try:
        return expander.expand(parse_intent_scene({**scene, "name": name}), pack, registry, file=file)
    except VidkitError as exc:
        if idx >= len(origins):
            raise
        source, pointer, exact = origins[idx]
        inside = f"/scenes/{name}/shots/"
        if written and exact and (exc.pointer or "").startswith(inside):
            pointer = pointer + (exc.pointer or "")[len(f"/scenes/{name}"):]
        raise VidkitError(exc.message, file=source, scene=exc.scene or name, second=exc.second, fix=exc.fix, pointer=pointer) from exc


def _at_scene(operation, origins: tuple, idx: int, name: str):
    try:
        return operation()
    except VidkitError as exc:
        if idx >= len(origins):
            raise
        source, pointer, _ = origins[idx]
        raise VidkitError(exc.message, file=source, scene=exc.scene or name, second=exc.second, fix=exc.fix, pointer=pointer) from exc


def _template(expander, scene: dict, templates: dict, file: str, name: str):
    params = scene.get("params", {})
    if not isinstance(params, dict):
        raise VidkitError("template params must be an object", scene=str(scene.get("name", "")), fix="write params as an object")
    return expander.expand_template(str(scene["template"]), params, templates, name, file)


def _validate_shot_shapes(scene: dict, file: str, origins: tuple, idx: int, name: str) -> None:
    shots = scene.get("shots")
    reason = "shots must be a nonempty list" if not isinstance(shots, list) or not shots else None
    for shot in shots if isinstance(shots, list) else ():
        if not isinstance(shot, dict) or "until" not in shot:
            reason = "each shot must be an object with until"
            break
        until = shot["until"]
        if not ((isinstance(until, str) and bool(until.strip())) or is_moment(until)):
            reason = "shot until must be a valid time or spoken phrase"
            break
        if any(key in shot and shot[key] is not None and not isinstance(shot[key], str) for key in ("mood", "transition")):
            reason = "shot mood and transition must be names"
            break
        picture = shot.get("picture")
        if "picture" in shot and (not isinstance(picture, dict) or not isinstance(picture.get("id"), str) or not picture["id"]):
            reason = "a shot picture must be an object with a picture id"
            break
        for key, required in (("clip", ("id", "from")), ("map", ("window",))):
            if key in shot and (not isinstance(shot[key], dict) or not all(field in shot[key] for field in required)):
                reason = f"a shot {key} must be an object with {', '.join(required)}"
                break
        card = shot.get("card")
        if "card" in shot and not (isinstance(card, dict) or isinstance(card, list) and all(isinstance(line, str) for line in card)):
            reason = "a shot card must be a list of text or a card object"
        if reason:
            break
    if reason:
        source, pointer, _ = origins[idx] if idx < len(origins) else (file, None, False)
        raise VidkitError(reason, file=source, scene=name, pointer=pointer, fix="use shots with until and a registered picture id")


def expand_intent_scenes(data: dict, file: str, diags: list[Diagnostic], origins: tuple = ()) -> tuple[list, dict[int, tuple[tuple[int, str, str, str], ...]]]:
    """Expand any scene dict with `shots` into low-level `cameras` and `layers`."""
    raw_scenes = data.get("scenes", [])
    pack_raw = data.get("pack", {}) if isinstance(data.get("pack"), dict) else {}
    resolve_looks(raw_scenes, pack_raw.get("looks", {}), file, diags)
    resolve_easings(raw_scenes, pack_raw.get("easings", {}))
    resolve_particle_presets(raw_scenes, pack_raw.get("particle_presets", {}))
    resolve_pack_defaults(raw_scenes, pack_raw.get("defaults", {}))
    if not isinstance(raw_scenes, list) or not any(isinstance(s, dict) and "shots" in s for s in raw_scenes):
        return raw_scenes, {}
    pack = parse_intent_pack(data.get("pack", {}) if isinstance(data.get("pack"), dict) else {})
    registry = parse_video_registry(_registry_with_subjects(data))
    expander = DefaultIntentExpander()
    tpl_expander = DefaultTemplateExpander()
    templates = data.get("templates", {}) if isinstance(data.get("templates"), dict) else {}
    pack_transitions = data.get("pack", {}).get("transitions", {}) if isinstance(data.get("pack"), dict) else {}
    out, reports = [], {}
    for idx, sc in enumerate(raw_scenes):
        if isinstance(sc, dict) and "template" in sc and "shots" not in sc:
            sc = _at_scene(lambda: _template(tpl_expander, sc, templates, file, str(sc.get("name", f"scene_{idx}"))), origins, idx, str(sc.get("name", f"scene_{idx}")))
        if not isinstance(sc, dict) or "shots" not in sc:
            out.append(sc)
            continue
        name = str(sc.get("name", f"scene_{idx}"))
        _validate_shot_shapes(sc, file, origins, idx, name)
        _check_intent_keys(sc, INTENT_SCENE_KEYS, file, name, f"/scenes/{name}", diags)
        for s_idx, shot in enumerate(sc.get("shots", ()) if isinstance(sc.get("shots"), list) else ()):
            _check_shot(shot, s_idx, file, name, diags)
            if isinstance(shot, dict) and "transition" in shot and pack_transitions:
                _at_scene(lambda: resolve_named_transition(str(shot["transition"]), pack_transitions, f"/scenes/{name}/shots/{s_idx}/transition", name, file), origins, idx, name)
        if any(d.severity == "error" and d.scene == name for d in diags):
            out.append({k: v for k, v in sc.items() if k != "shots"})
            continue
        res = _expand_one(expander, sc, pack, registry, file, origins, idx, name, sc is raw_scenes[idx])
        expanded = expansion_to_dict(res)
        expanded.pop("shots", None)
        out.append(expanded)
        reports[idx] = tuple((e.layer_index, e.fx, e.source_kind, e.detail) for e in res.report)
    return out, reports


def _depth_layer(layer: Layer, extra: dict) -> Layer:
    """Wrap `layer` in a `DepthLayer` when it has `depth` or `tilt_deg` (VK-138); the blur is `blur_max` times how far `depth` is from `focus_depth`, capped at 1."""
    if "depth" not in extra and "tilt_deg" not in extra:
        return layer
    depth, focus = float(extra.get("depth", 0.0)), float(extra.get("focus_depth", 0.0))
    blur = float(extra.get("blur_max", 12.0)) * min(1.0, abs(depth - focus))
    return DepthLayer(layer, blur, float(extra.get("tilt_deg", 0.0)), depth, focus)


_WRAPPER_KEYS = ("mask", "blend", "enter", "exit", "emphasis", "keys", "depth", "tilt_deg", "parent", "track", "react")


def _reject_wrapper_on_reader(spec: BaseLayerSpec, extra: dict, pointer: str, in_group: bool = False) -> None:
    """A layer that reads what lies below it (`adjust`, `effect`, `warp`) cannot be wrapped: the wrapper draws it on a clear canvas, so it would read nothing (VK-129)."""
    if getattr(spec, "fx", None) not in ("adjust", "effect", "warp"):
        return
    bad = [k for k in _WRAPPER_KEYS if k in extra]
    if bad:
        raise VidkitError(f"layer `fx: {spec.fx}` reads what lies below it, so it cannot have {', '.join('`' + k + '`' for k in bad)}", pointer=pointer, fix=("remove those keys from it and put them on the group that holds it" if in_group else 'put the layer in a group: {"fx": "group", "layers": [...], "enter": ...}, so the keys move the group and the grade reads only what is in it'))


def wrap_layer_ai_first(layer: Layer, spec: BaseLayerSpec, scope, parents: ParentRegistry | None = None, pointer: str = "", in_group: bool = False) -> Layer:
    """Wrap `layer` with `MaskedLayer`, `AnimatedLayer` and parenting when AI-first keys are present (`VK-114`, `VK-115`, `VK-128`)."""
    extra = getattr(spec, "extra", {}) or {}
    _reject_wrapper_on_reader(spec, extra, pointer, in_group)
    mask_cfg, blend_mode = extra.get("mask"), extra.get("blend")
    if mask_cfg or blend_mode:
        box, missing_subj = None, None
        feather = float(mask_cfg.get("feather", 0.0)) if isinstance(mask_cfg, dict) else 0.0
        if isinstance(mask_cfg, dict) and "box" in mask_cfg:
            box = tuple(int(v) for v in mask_cfg["box"])
        elif isinstance(mask_cfg, dict) and "subject" in mask_cfg:
            pic_id = getattr(spec, "picture", None) or ""
            subj = scope.subjects.get(pic_id, {}).get(mask_cfg["subject"])
            if subj:
                box = tuple(int(v) for v in subj)
            else:
                missing_subj = str(mask_cfg["subject"])
        layer = MaskedLayer(layer, PillowBlender(), mode=str(blend_mode or "normal"), mask_box=box, feather=feather, missing_subject=missing_subj)
    layer = _depth_layer(layer, extra)
    return _parent_layer(layer, _own_motion(layer, extra, scope, pointer), extra, parents, pointer)


def _key_motion(layer: Layer, extra: dict, scope, pointer: str):
    """The motion of `enter`, `exit`, `emphasis` or `keys`, or `None`; the `t` of a key goes through `scope.at`, so on a timeline clip it counts from the start of the clip (VK-166, design 4.6)."""
    enter, exit_n, emph_raw, raw_keys = extra.get("enter"), extra.get("exit"), extra.get("emphasis"), extra.get("keys")
    emph = emph_raw if isinstance(emph_raw, str) else None
    if not (enter or exit_n or emph or raw_keys):
        return None
    if raw_keys:
        at = scope.at if scope is not None else float
        keys = tuple((float(at(k["t"])), float(k.get("x", 0.0)), float(k.get("y", 0.0)), float(k.get("scale", 1.0)), float(k.get("opacity", 1.0)), float(k.get("rotate", 0.0))) for k in raw_keys)
        resolver = StandardEasingResolver()
        eases = tuple(resolver.resolve(str(k["ease"]), f"{pointer}/keys/{i}/ease") if "ease" in k else None for i, k in enumerate(raw_keys))
        return KeyframeLayerMotion(keys, eases)
    return KeyframeLayerMotion(named_motion_keys(enter=enter, exit_name=exit_n, emphasis=emph, span=layer.span), None)


def _own_motion(layer: Layer, extra: dict, scope, pointer: str):
    """All motion sources of one layer (`keys`, then `react`, then `track`) as one `LayerMotion`, or `None` (D-200 PRB-1)."""
    parts = [m for m in (_key_motion(layer, extra, scope, pointer),
                         react_motion(extra["react"], scope, f"{pointer}/react") if "react" in extra else None,
                         track_motion(extra["track"], scope, f"{pointer}/track") if "track" in extra else None) if m is not None]
    return parts[0] if len(parts) == 1 else ComposedMotion(parts) if parts else None


def _parent_layer(layer: Layer, own, extra: dict, parents: ParentRegistry | None, pointer: str) -> Layer:
    """Wrap the layer once with its motion; apply `parent` (add the parent's final motion) and `id` (let later layers follow this one), VK-128."""
    follows = None
    if parents is not None and extra.get("parent"):
        raw = extra.get("parent_offset", (0.0, 0.0))
        if not (isinstance(raw, (list, tuple)) and len(raw) == 2 and all(isinstance(v, (int, float)) for v in raw)):
            raise VidkitError(f"`parent_offset` {raw!r} is not a pair of numbers", pointer=pointer, fix='write `"parent_offset": [dx, dy]` in pixels')
        link = ParentLink(str(extra.get("id", "")), str(extra["parent"]), (float(raw[0]), float(raw[1])))
        own, follows = parents.follow(link, own, pointer), link.parent
    if parents is not None and extra.get("id"):
        parents.declare(str(extra["id"]), own, layer.span, pointer)
    return layer if own is None else AnimatedLayer(layer, own, follows)
