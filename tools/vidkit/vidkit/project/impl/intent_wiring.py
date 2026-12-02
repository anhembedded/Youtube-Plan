"""Project-level wiring from intent scenes in scenes.json to SceneFileReader (D-196, VK-113)."""
from __future__ import annotations

import difflib

from vidkit.core import PillowBlender
from vidkit.intent import (
    CLIP_INTENT_KEYS, DefaultIntentExpander, DefaultTemplateExpander, INTENT_SCENE_KEYS,
    MAP_INTENT_KEYS, PICTURE_INTENT_KEYS, SHOT_KEYS,
    expansion_to_dict, parse_intent_pack, parse_intent_scene, parse_video_registry, resolve_named_transition,
)
from vidkit.scene import AnimatedLayer, KeyframeLayerMotion, Layer, MaskedLayer, ParentLink, ParentRegistry, named_motion_keys

from ..models.scene_model import BaseLayerSpec, Diagnostic

__all__ = ["expand_intent_scenes", "wrap_layer_ai_first"]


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


def expand_intent_scenes(data: dict, file: str, diags: list[Diagnostic]) -> tuple[list, dict[int, tuple[tuple[int, str, str, str], ...]]]:
    """Expand any scene dict with `shots` into low-level `cameras` and `layers`."""
    raw_scenes = data.get("scenes", [])
    if not isinstance(raw_scenes, list) or not any(isinstance(s, dict) and "shots" in s for s in raw_scenes):
        return raw_scenes, {}
    pack = parse_intent_pack(data.get("pack", {}) if isinstance(data.get("pack"), dict) else {})
    reg_raw = dict(data.get("registry", {})) if isinstance(data.get("registry"), dict) else {}
    if "subjects" in data and isinstance(data["subjects"], dict):
        pics = dict(reg_raw.get("pictures", {}))
        for pid, boxes in data["subjects"].items():
            if pid in pics and "subjects" not in pics[pid] and isinstance(boxes, dict):
                pics[pid] = {**pics[pid], "subjects": boxes}
        reg_raw["pictures"] = pics
    registry = parse_video_registry(reg_raw)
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


def wrap_layer_ai_first(layer: Layer, spec: BaseLayerSpec, scope, parents: ParentRegistry | None = None, pointer: str = "") -> Layer:
    """Wrap `layer` with `MaskedLayer`, `AnimatedLayer` and parenting when AI-first keys are present (`VK-114`, `VK-115`, `VK-128`)."""
    extra = getattr(spec, "extra", {}) or {}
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
        else:
            keys = named_motion_keys(enter=enter, exit_name=exit_n, emphasis=emph, span=layer.span)
        layer = AnimatedLayer(layer, KeyframeLayerMotion(keys))
    return _parent_layer(layer, extra, parents, pointer)


def _parent_layer(layer: Layer, extra: dict, parents: ParentRegistry | None, pointer: str) -> Layer:
    """Apply `follow` (add the parent's motion) and `id` (let later layers follow this one), VK-128."""
    if parents is None or not (extra.get("id") or extra.get("follow")):
        return layer
    own = layer.motion if isinstance(layer, AnimatedLayer) else None
    inner = layer.inner if isinstance(layer, AnimatedLayer) else layer
    if extra.get("follow"):
        raw = extra.get("follow_offset", (0.0, 0.0))
        link = ParentLink(str(extra.get("id", "")), str(extra["follow"]), (float(raw[0]), float(raw[1])))
        own = parents.follow(link, own, pointer)
        layer = AnimatedLayer(inner, own, link.parent)
    if extra.get("id"):
        parents.declare(str(extra["id"]), own, inner.span, pointer)
    return layer
