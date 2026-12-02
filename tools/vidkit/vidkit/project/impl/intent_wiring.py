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
from vidkit.scene import AnimatedLayer, KeyframeLayerMotion, Layer, MaskedLayer, ParentLink, ParentRegistry, named_motion_keys

from .envelope_motion import react_motion
from .track_motion import track_motion
from ..models.scene_model import BaseLayerSpec, Diagnostic

__all__ = ["expand_intent_scenes", "resolve_easings", "resolve_looks", "wrap_layer_ai_first"]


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
                fix = f"use `{near[0]}`" if near else "define it under `pack.looks` in scenes.json"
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


def expand_intent_scenes(data: dict, file: str, diags: list[Diagnostic]) -> tuple[list, dict[int, tuple[tuple[int, str, str, str], ...]]]:
    """Expand any scene dict with `shots` into low-level `cameras` and `layers`."""
    raw_scenes = data.get("scenes", [])
    pack_raw = data.get("pack", {}) if isinstance(data.get("pack"), dict) else {}
    resolve_looks(raw_scenes, pack_raw.get("looks", {}), file, diags)
    resolve_easings(raw_scenes, pack_raw.get("easings", {}))
    resolve_particle_presets(raw_scenes, pack_raw.get("particle_presets", {}))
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
            sc = tpl_expander.expand_template(str(sc["template"]), dict(sc.get("params", {})), templates, str(sc.get("name", f"scene_{idx}")), file)
        if not isinstance(sc, dict) or "shots" not in sc:
            out.append(sc)
            continue
        name = str(sc.get("name", f"scene_{idx}"))
        _check_intent_keys(sc, INTENT_SCENE_KEYS, file, name, f"/scenes/{name}", diags)
        for s_idx, shot in enumerate(sc.get("shots", ()) if isinstance(sc.get("shots"), list) else ()):
            _check_shot(shot, s_idx, file, name, diags)
            if isinstance(shot, dict) and "transition" in shot and pack_transitions:
                resolve_named_transition(str(shot["transition"]), pack_transitions, f"/scenes/{name}/shots/{s_idx}/transition", name, file)
        if any(d.severity == "error" and d.scene == name for d in diags):
            out.append({k: v for k, v in sc.items() if k != "shots"})
            continue
        res = expander.expand(parse_intent_scene(sc), pack, registry, file=file)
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


def _reject_wrapper_on_reader(spec: BaseLayerSpec, extra: dict, pointer: str) -> None:
    """A layer that reads what lies below it (`adjust`, `effect`, `warp`) cannot be wrapped: the wrapper draws it on a clear canvas, so it would read nothing (VK-129)."""
    if getattr(spec, "fx", None) not in ("adjust", "effect", "warp"):
        return
    bad = [k for k in _WRAPPER_KEYS if k in extra]
    if bad:
        raise VidkitError(f"layer `fx: {spec.fx}` reads what lies below it, so it cannot have {', '.join('`' + k + '`' for k in bad)}", pointer=pointer, fix="remove those keys, or put the effect on the layer that should move and use `span` to time the grade")


def wrap_layer_ai_first(layer: Layer, spec: BaseLayerSpec, scope, parents: ParentRegistry | None = None, pointer: str = "") -> Layer:
    """Wrap `layer` with `MaskedLayer`, `AnimatedLayer` and parenting when AI-first keys are present (`VK-114`, `VK-115`, `VK-128`)."""
    extra = getattr(spec, "extra", {}) or {}
    _reject_wrapper_on_reader(spec, extra, pointer)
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
    enter, exit_n, emph_raw, raw_keys = extra.get("enter"), extra.get("exit"), extra.get("emphasis"), extra.get("keys")
    emph = emph_raw if isinstance(emph_raw, str) else None
    if enter or exit_n or emph or raw_keys:
        if raw_keys:
            keys = tuple((float(k["t"]), float(k.get("x", 0.0)), float(k.get("y", 0.0)), float(k.get("scale", 1.0)), float(k.get("opacity", 1.0)), float(k.get("rotate", 0.0))) for k in raw_keys)
            resolver = StandardEasingResolver()
            eases = tuple(resolver.resolve(str(k["ease"]), f"{pointer}/keys/{i}/ease") if "ease" in k else None for i, k in enumerate(raw_keys))
        else:
            keys, eases = named_motion_keys(enter=enter, exit_name=exit_n, emphasis=emph, span=layer.span), None
        layer = AnimatedLayer(layer, KeyframeLayerMotion(keys, eases))
    return _track_layer(_react_layer(_parent_layer(_depth_layer(layer, extra), extra, parents, pointer), extra, scope, pointer), extra, scope, pointer)


def _track_layer(layer: Layer, extra: dict, scope, pointer: str) -> Layer:
    """Make the layer follow a path made by `video-track` when the scene file has `track` (VK-135)."""
    if "track" not in extra:
        return layer
    return AnimatedLayer(layer, track_motion(extra["track"], scope, f"{pointer}/track"))


def _react_layer(layer: Layer, extra: dict, scope, pointer: str) -> Layer:
    """Make the layer pulse with the voice or the music when the scene file has `react` (VK-139)."""
    if "react" not in extra:
        return layer
    return AnimatedLayer(layer, react_motion(extra["react"], scope, f"{pointer}/react"))


def _parent_layer(layer: Layer, extra: dict, parents: ParentRegistry | None, pointer: str) -> Layer:
    """Apply `parent` (add the parent's motion) and `id` (let later layers follow this one), VK-128."""
    if parents is None or not (extra.get("id") or extra.get("parent")):
        return layer
    own = layer.motion if isinstance(layer, AnimatedLayer) else None
    inner = layer.inner if isinstance(layer, AnimatedLayer) else layer
    if extra.get("parent"):
        raw = extra.get("parent_offset", (0.0, 0.0))
        if not (isinstance(raw, (list, tuple)) and len(raw) == 2 and all(isinstance(v, (int, float)) for v in raw)):
            raise VidkitError(f"`parent_offset` {raw!r} is not a pair of numbers", pointer=pointer, fix='write `"parent_offset": [dx, dy]` in pixels')
        link = ParentLink(str(extra.get("id", "")), str(extra["parent"]), (float(raw[0]), float(raw[1])))
        own = parents.follow(link, own, pointer)
        layer = AnimatedLayer(inner, own, link.parent)
    if extra.get("id"):
        parents.declare(str(extra["id"]), own, inner.span, pointer)
    return layer
