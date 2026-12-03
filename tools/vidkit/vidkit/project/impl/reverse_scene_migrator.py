"""Recognise the picture, card and credit pattern of a `layers` scene and say it as `shots` (D-205 3.3, VK-153)."""
from __future__ import annotations

import copy

from vidkit.intent import (
    DefaultIntentExpander, expansion_to_dict, parse_intent_pack, parse_intent_scene, parse_video_registry,
)

from ..contracts.scene_migrator import SceneMigrator
from .fx_names import canonical_fx

__all__ = ["ReverseSceneMigrator"]

_PICTURE, _CARD, _CREDIT, _MAP = "FX-02", "FX-07", "FX-19", "FX-08"
_PICTURE_KEYS = ("fx", "camera", "picture", "span", "transparent", "backdrop", "source")


def _norm(scene: dict) -> dict:
    """The scene as the expander would write it, with camera names replaced by their order so the two can be compared."""
    cams = scene.get("cameras", {}) if isinstance(scene.get("cameras"), dict) else {}
    names = {name: f"cam{i}" for i, name in enumerate(cams)}
    layers = []
    for layer in scene.get("layers", []):
        layer = dict(layer)
        layer["fx"] = canonical_fx(layer.get("fx"))
        if "camera" in layer:
            layer["camera"] = names.get(layer["camera"], layer["camera"])
        layers.append(layer)
    return {"layers": layers, "cameras": {names[k]: v for k, v in cams.items()}}


def _first_difference(a: object, b: object, path: str = "") -> str:
    """Where two normalised scenes first differ, as `path: old -> new` (the migrator's reason)."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b:
                return f"{path}/{k}: {'missing in the original' if k not in a else 'the intent layer cannot write it'}"
            if a[k] != b[k]:
                return _first_difference(a[k], b[k], f"{path}/{k}")
        return ""
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return f"{path}: {len(a)} entries in the original, {len(b)} after expansion"
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y:
                return _first_difference(x, y, f"{path}[{i}]")
        return ""
    return f"{path}: {a!r} (original) vs {b!r} (expanded)" if a != b else ""


def _ends(track: dict, layer: dict) -> list[int]:
    """Indices in `places` of the two end points of a straight track, or `[]` when an end is not a listed place."""
    pts = track.get("points")
    spots = [[p.get("lon"), p.get("lat")] for p in layer.get("places", []) if isinstance(p, dict)]
    return [spots.index(list(q)) for q in pts] if isinstance(pts, list) and len(pts) == 2 and all(list(q) in spots for q in pts) else []


def _count_keys(node: object) -> int:
    if isinstance(node, dict):
        return len(node) + sum(_count_keys(v) for v in node.values())
    if isinstance(node, list):
        return sum(_count_keys(v) for v in node)
    return 0


def _localized(node: object) -> bool:
    if isinstance(node, dict):
        return "$lang" in node or any(_localized(v) for v in node.values())
    return isinstance(node, list) and any(_localized(v) for v in node)


class ReverseSceneMigrator(SceneMigrator):
    """Recognise one base picture, one `over` picture, one card and one credit over the whole scene; prove the result by expanding it.

    >>> ReverseSceneMigrator().migrate({"name": "S", "layers": [{"fx": "FX-05"}]}, {}, {})[0] is None
    True
    """

    def migrate(self, scene: dict, pack: dict, registry: dict) -> tuple[dict | None, str]:
        """See `SceneMigrator.migrate`; the proof is that `DefaultIntentExpander` gives back the same layers and cameras."""
        if "shots" in scene:
            return None, "already written with shots"
        if pack.get("defaults") or _localized(pack):
            return None, "pack.defaults requires comparison after localization and preprocessing; scene kept unchanged"
        shot, reason = self._shot(scene, pack, registry)
        if shot is None:
            return None, reason
        migrated = {k: v for k, v in copy.deepcopy(scene).items() if k not in ("layers", "cameras")}
        migrated["shots"] = [shot]
        try:
            built = expansion_to_dict(DefaultIntentExpander().expand(
                parse_intent_scene(migrated), parse_intent_pack(pack), parse_video_registry(registry)))
        except Exception as e:  # any expander refusal means the intent layer cannot say it
            return None, f"the intent layer refused it: {getattr(e, 'message', e)}"
        why = _first_difference(_norm(scene), _norm(built))
        return (None, why) if why else (migrated, "")

    @staticmethod
    def keys_of(scene: dict) -> int:
        """Number of JSON keys of a scene, nested ones included (CR-2 of EPIC-039G)."""
        return _count_keys(scene)

    def _shot(self, scene: dict, pack: dict, registry: dict) -> tuple[dict | None, str]:
        layers = scene.get("layers")
        cams = scene.get("cameras", {}) if isinstance(scene.get("cameras"), dict) else {}
        if not isinstance(layers, list) or not layers:
            return None, "no layers"
        shot: dict = {"until": "end"}
        pics = registry.get("pictures", {}) if isinstance(registry.get("pictures"), dict) else {}
        for i, layer in enumerate(layers):
            code, span = canonical_fx(layer.get("fx")), layer.get("span")
            if code == _PICTURE:
                why = self._picture(shot, layer, cams, pics, i)
            elif code in (_CARD, _CREDIT):
                why = self._text(shot, layer, code, pack, registry, i)
            elif code == _MAP:
                why = self._map(shot, layer, i)
            else:
                why = f"/layers/{i}: effect {layer.get('fx')!r} has no intent form"
            if why:
                return None, why
            if code == _PICTURE and span != [0, "end"]:
                return None, f"/layers/{i}/span: {span!r} is not the whole shot"
        pic = shot.get("picture")
        if pic and "backdrop" in pic and "over" not in shot and (pack.get("picture") or {}).get("backdrop") == pic["backdrop"]:
            del pic["backdrop"]                 # the pack's picture default says it
        if not any(k in shot for k in ("picture", "over", "card", "credit", "map")):
            return None, "nothing recognised"
        return shot, ""

    @staticmethod
    def _picture(shot: dict, layer: dict, cams: dict, pics: dict, i: int) -> str:
        extra = set(layer) - set(_PICTURE_KEYS)
        if extra:
            return f"/layers/{i}/{sorted(extra)[0]}: the intent layer cannot say it"
        pid, cam = layer.get("picture"), cams.get(layer.get("camera"), {})
        if pid not in pics:
            return f"/layers/{i}/picture: {pid!r} is not in registry.pictures (add its size)"
        keys = cam.get("keys", [])
        if layer.get("transparent"):
            if "backdrop" in layer or "source" in layer:
                return f"/layers/{i}/{'backdrop' if 'backdrop' in layer else 'source'}: an overlay picture cannot carry it in shots"
            if set(cam) - {"picture", "keys", "ease", "through", "units"} or not isinstance(keys, list) or not keys:
                return f"/cameras/{layer.get('camera')}: unsupported overlay camera"
            shot.setdefault("over", []).append({"id": pid, **{k: copy.deepcopy(cam[k]) for k in ("keys", "ease", "through", "units") if k in cam}})
            return ""
        if "picture" in shot:
            return f"/layers/{i}: a second base picture (parallax stack)"
        if set(cam) - {"picture", "keys", "ease", "through", "units"} or not isinstance(keys, list) or not keys or not all(isinstance(k, dict) and {"t", "x", "y", "w"} <= set(k) for k in keys):
            return f"/cameras/{layer.get('camera')}: unsupported camera keys"
        simple = len(keys) == 2 and keys[0].get("t") == 0 and keys[1].get("t") == "end" and keys[0].get("x") == keys[1].get("x") and keys[0].get("y") == keys[1].get("y") and set(cam) == {"picture", "keys"}
        shot["picture"] = ({"id": pid, "frame": [keys[0]["x"], keys[0]["y"], keys[0]["w"], keys[1]["w"]]} if simple
                           else {"id": pid, **{k: copy.deepcopy(cam[k]) for k in ("keys", "ease", "through", "units") if k in cam}})
        shot["picture"].update({k: copy.deepcopy(layer[k]) for k in ("backdrop", "source") if k in layer})
        return ""

    @staticmethod
    def _map(shot: dict, layer: dict, i: int) -> str:
        if "map" in shot or "window" not in layer:
            return f"/layers/{i}: a map needs one map with a window"
        places = [p.get("name") for p in layer.get("places", []) if isinstance(p, dict)]
        traces = [{"between": [places[j] for j in _ends(t, layer)], "span": copy.deepcopy(t["span"])} for t in layer.get("tracks", []) if isinstance(t, dict) and "span" in t and _ends(t, layer)]
        m = {"window": copy.deepcopy(layer["window"]), "places": places, "footer": layer.get("footer", "")}
        m.update({k: copy.deepcopy(layer[k]) for k in ("span", "descend_from") if k in layer})
        if traces:
            m["trace"] = traces
        shot["map"] = m
        return ""

    @staticmethod
    def _text(shot: dict, layer: dict, code: str, pack: dict, registry: dict, i: int) -> str:
        if code == _CARD:
            if "card" in shot or "card" not in pack:
                return f"/layers/{i}: a card needs one card and pack.card"
            shot["card"] = {k: copy.deepcopy(layer[k]) for k in ("lines", "span", "y", "size", "column", "opacity", "panel") if k in layer}
            return ""
        if "credit" in shot or "credit" not in pack:
            return f"/layers/{i}: a credit needs one credit and pack.credit"
        cid = str(layer.get("text", ""))
        if cid not in (registry.get("credits") or {}):
            return f"/layers/{i}/text: {cid!r} is not in registry.credits"
        opts = {k: copy.deepcopy(layer[k]) for k in ("span", "edge", "panel") if k in layer and (k != "span" or layer[k] != [0, "end"])}
        shot["credit"] = {"id": cid, **opts} if opts else cid
        return ""
