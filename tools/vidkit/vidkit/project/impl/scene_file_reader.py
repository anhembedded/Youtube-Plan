"""Single-pass reader and schema validator for scenes.json (EPIC-016D, CR-5, VK-42)."""
from __future__ import annotations
import json
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any
from vidkit.core import Reporter, VidkitError
from ..contracts.scene_reader import SceneReader
from ..models import scene_keys
from ..models.scene_model import (
    BaseLayerSpec, BracketLayerSpec, CameraKeySpec, CameraSpec, CardLayerSpec,
    Diagnostic, FootageLayerSpec, GridLayerSpec, JoinSpec,
    JourneyLayerSpec, LoudnessSpec, LoupeLayerSpec, MapDeclarationSpec,
    PanLayerSpec, PushLayerSpec, SceneFileSpec, SceneMusicSpec,
    SceneSpec, SfxSpec, SoundLevelSpec, SplitLayerSpec, SpotlightLayerSpec,
    SubtitleOverrideSpec, TimelineLayerSpec, TitleSpec, TrackLayerSpec,
)
from ..models.caption_layer_specs import DatelineLayerSpec, EndCardLayerSpec, MiniMapLayerSpec, ObjectCaptionLayerSpec, SourceTagLayerSpec
from ..models.war_layer_specs import ArtilleryFlashLayerSpec, DocumentHighlightLayerSpec
from .scene_file_guard import localize
from .intent_wiring import expand_intent_scenes
from .scene_includes import resolve_includes, scene_pointer
from .fx_names import canonical_fx
from .camera_units import mixed_camera_units
from .pack_tables import with_pack_tables
from .scene_key_checker import check_keys, check_kinds
from .scene_subjects import parse_subjects

__all__ = ["SceneFileReader", "parse_layer_spec"]


def parse_layer_spec(s: dict) -> BaseLayerSpec:
    """Parse a raw layer dict into its corresponding typed BaseLayerSpec subclass."""
    fx = canonical_fx(s.get("fx", ""))
    source = s.get("source")
    span = tuple(s["span"]) if "span" in s else None
    return SceneFileReader()._build_layer_spec(fx, s, source, span)

def _contains_lang(value: object) -> bool:
    if isinstance(value, dict):
        return "$lang" in value or any(_contains_lang(v) for v in value.values())
    return isinstance(value, list) and any(_contains_lang(v) for v in value)

def _picked_by_lang(scene: object) -> bool:
    """True when `$lang` chooses the whole scene or its `layers` (the translation is picked before the scene is read, so a layer cannot be pointed at).

    >>> _picked_by_lang({"layers": {"$lang": {"en": []}}}), _picked_by_lang({"layers": [], "title": {"$lang": {"en": 1}}})
    (True, False)
    """
    return isinstance(scene, dict) and ("$lang" in scene or (isinstance(scene.get("layers"), dict) and "$lang" in scene["layers"]))


def top_keys() -> tuple[str, ...]:
    """Return top-level key names from the key catalogue."""
    return tuple(k.name for k in scene_keys.TOP_KEYS)


def common_layer_fields() -> tuple[str, ...]:
    """Return common layer key names from the key catalogue."""
    return tuple(k.name for k in scene_keys.COMMON_LAYER_KEYS)


def fx_fields() -> tuple[tuple[str, tuple[str, ...]], ...]:
    """Return `(fx_code, key_names)` pairs from the key catalogue."""
    return tuple((fx, tuple(k.name for k in keys)) for fx, keys in scene_keys.FX_KEYS)


class SceneFileReader(SceneReader):
    """Parses and validates scenes.json in a single pass with typo detection."""

    def __init__(self, particle_presets: dict[str, dict] | None = None, looks: dict[str, dict] | None = None, easings: dict[str, str] | None = None,
                 defaults: dict | None = None) -> None:
        """The tables of the niche pack a compiled timeline may name: `particle_presets`, `looks`, `easings` and `defaults` (VK-133, VK-129, VK-130, VK-144, VK-177)."""
        self._pack_tables = {k: v for k, v in (("particle_presets", particle_presets), ("looks", looks), ("easings", easings), ("defaults", defaults)) if v}

    def read(self, path: Path, lang: str, reporter: Reporter | None = None) -> SceneFileSpec:
        if not path.is_file():
            raise VidkitError("the project has no scene file", file=str(path),
                              fix="create scenes.json next to project.json, or name the file in `inputs.scenes`")
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise VidkitError(f"the scene file is not valid JSON: {e.msg} at line {e.lineno}",
                              file=str(path), fix="fix the syntax of scenes.json") from e

        raw, origins, positions = resolve_includes(raw, path)
        raw_scenes = raw.get("scenes", [])
        where = tuple((str((origins[i] if i < len(origins) else path).resolve()), scene_pointer(positions[i]) if i < len(positions) else "", not _picked_by_lang(sc))
                      for i, sc in enumerate(raw_scenes if isinstance(raw_scenes, list) else ()))
        pack = raw.get("pack", {})
        defaults = (pack.get("defaults", {}).get("fx") if isinstance(pack.get("defaults", {}), dict) else True) if isinstance(pack, dict) else bool(pack)
        defaults = defaults or _contains_lang(pack)
        error_where = tuple((where[i][0], where[i][1], where[i][2] and not defaults and isinstance(sc, dict) and "shots" not in sc and "template" not in sc and not _contains_lang(sc.get("layers"))) for i, sc in enumerate(raw_scenes if isinstance(raw_scenes, list) else ()))
        top_only = {k: v for k, v in raw.items() if k != "scenes"}
        data = localize(top_only, lang, str(path))
        if isinstance(raw_scenes, list):
            data["scenes"] = [
                localize({"scenes": [sc]}, lang, str(origins[i] if i < len(origins) else path))["scenes"][0]
                if isinstance(sc, dict) else sc
                for i, sc in enumerate(raw_scenes)
            ]
        else:
            data["scenes"] = raw_scenes
        diagnostics: list[Diagnostic] = []
        spec = self._parse_and_validate(data, str(path), diagnostics, origins, where, error_where)
        self._report_diagnostics(diagnostics, reporter, str(path))
        return spec

    def read_data(self, data: dict, file: str, reporter: Reporter | None = None) -> SceneFileSpec:
        """The spec of scene data already in memory, as a compiled timeline hands it over (no `$lang`, no `include`); a scene's `join` is the transition into it (VK-166)."""
        scenes = data.get("scenes", [])
        joins = [self._parse_join(sc.get("join"), file, []) if isinstance(sc, dict) else None for sc in scenes]
        plain = {**data, "scenes": [{k: v for k, v in sc.items() if k != "join"} if isinstance(sc, dict) else sc for sc in scenes]}
        diagnostics: list[Diagnostic] = []
        plain = with_pack_tables(plain, self._pack_tables)
        spec = self._parse_and_validate(plain, file, diagnostics)
        self._report_diagnostics(diagnostics, reporter, file)
        return replace(spec, scenes=tuple(replace(sc, join=joins[k]) for k, sc in enumerate(spec.scenes)))

    def _parse_and_validate(self, data: dict, file: str, diags: list[Diagnostic], origins: tuple[Path, ...] = (), where: tuple = (), error_where: tuple = ()) -> SceneFileSpec:
        check_keys(data, scene_keys.TOP_KEYS, file, None, None, diags)
        top_ok = check_kinds(data, scene_keys.TOP_KEYS, file, None, None, diags)
        if "pictures" not in data:
            diags.append(Diagnostic("error", file, None, None, "pictures", "the scene file has no 'pictures' table", "write 'pictures': {'VA-01': 'file.png', ...}"))

        version = int(data.get("version", data.get("$schema_version", data.get("schema", 1)))) if top_ok else 1
        tail = float(data.get("tail", 0.0)) if top_ok else 0.0
        lang = data.get("lang")
        phrases = data.get("phrases", {})
        pictures = dict(data.get("pictures", {})) if isinstance(data.get("pictures", {}), dict) else {}
        clips = dict(data.get("clips", {})) if isinstance(data.get("clips", {}), dict) else {}

        raw_scenes, intent_reports = expand_intent_scenes(data, file, diags, where) if top_ok else (data.get("scenes", []), {})
        scenes = tuple(replace(self._parse_scene(s, k, str(origins[k] if k < len(origins) else file), diags, where[k] if k < len(where) else None, intent_reports.get(k, ())), error_origin=error_where[k] if k < len(error_where) else None) for k, s in enumerate(raw_scenes) if isinstance(s, dict)) if top_ok else ()
        join, loudness = self._parse_join(data.get("join"), file, diags), self._parse_loudness(data.get("loudness"), file, diags)
        diags.extend(mixed_camera_units(raw_scenes, file) if top_ok else [])
        levels = self._parse_sound_levels(data.get("sound_levels", {}), file, diags)
        voice_db = float(data["voice_mean_db"]) if top_ok and "voice_mean_db" in data else None
        music_db = float(data["music_below_db"]) if top_ok and "music_below_db" in data else None
        source_size = int(data["source_size"]) if top_ok and "source_size" in data else None

        tones = dict(data.get("picture_tones", {})) if isinstance(data.get("picture_tones", {}), dict) else {}
        motions = dict(data.get("motions", {})) if isinstance(data.get("motions", {}), dict) else {}
        subjects = parse_subjects(data.get("subjects", {}), pictures, file, diags) if top_ok else {}
        return SceneFileSpec(version, tail, lang, phrases, pictures, clips, scenes, join, loudness, levels, voice_db, music_db, source_size, tones, motions, subjects)

    def _parse_scene(self, s: dict, idx: int, file: str, diags: list[Diagnostic], origin: tuple[str, str, bool] | None = None,
                     intent_report: tuple[tuple[int, str, str, str], ...] = ()) -> SceneSpec:
        name = str(s.get("name", f"scene_{idx}"))
        check_keys(s, scene_keys.SCENE_KEYS, file, name, None, diags)
        ok = check_kinds(s, scene_keys.SCENE_KEYS, file, name, None, diags)
        source = str(s.get("source", ""))
        cameras = {k: self._parse_camera(k, v, name, file, diags) for k, v in s.get("cameras", {}).items()}
        layers = tuple(self._parse_layer(layer, k, name, file, diags) for k, layer in enumerate(s.get("layers", [])))
        title = self._parse_title(s.get("title"), name, file, diags)
        subtitles = bool(s.get("subtitles", True))
        sub_override = self._parse_sub_override(s.get("subtitle"), name, file, diags)
        sfx = tuple(self._parse_sfx(item, k, name, file, diags) for k, item in enumerate(s.get("sfx", [])))
        music = tuple(self._parse_music(s.get("music"), name, file, diags))
        sy = float(s["source_y"]) if ok and "source_y" in s else None
        return SceneSpec(name, source, cameras, layers, title, subtitles, sub_override, sfx, music, sy, s.get("source_column"), origin, intent_report)

    def _parse_camera(self, name: str, spec: dict, scene: str, file: str, diags: list[Diagnostic]) -> CameraSpec:
        check_keys(spec, scene_keys.CAMERA_KEYS, file, scene, None, diags)
        ok = check_kinds(spec, scene_keys.CAMERA_KEYS, file, scene, None, diags)
        picture = str(spec.get("picture", ""))
        if not picture:
            diags.append(Diagnostic("error", file, scene, None, "picture", f"camera {name!r} has no picture", "add 'picture': 'VA-xx'"))
        keys = []
        for k in spec.get("keys", []):
            check_keys(k, scene_keys.CAMERA_KEY_KEYS, file, scene, None, diags)
            if check_kinds(k, scene_keys.CAMERA_KEY_KEYS, file, scene, None, diags):
                keys.append(CameraKeySpec(k["t"], float(k["x"]), float(k["y"]), float(k["w"])))
        ease = spec.get("ease", "smooth")
        through = float(spec.get("through", 0.0)) if ok else 0.0
        units = spec.get("units", "px")
        if units not in ("px", "ratio"):
            diags.append(Diagnostic("error", file, scene, None, "units", "camera units must be px or ratio", "set units to px or ratio"))
        return CameraSpec(name, picture, tuple(keys), ease, through, units)

    def _parse_layer(self, spec: dict, idx: int, scene: str, file: str, diags: list[Diagnostic]) -> BaseLayerSpec:
        raw_fx = spec.get("fx", "")
        if not isinstance(raw_fx, str):
            diags.append(Diagnostic("error", file, scene, idx, "fx", "layer `fx` must be a string", "write an effect name such as `micro-push` or a code such as `FX-01`"))
            return BaseLayerSpec("unknown")
        fx = canonical_fx(raw_fx)
        if not fx:
            diags.append(Diagnostic("error", file, scene, idx, "fx", "layer entry missing 'fx'", "add 'fx': a name such as 'micro-push' or a code such as 'FX-01'"))
            return BaseLayerSpec("unknown")
        allowed = scene_keys.COMMON_LAYER_KEYS + scene_keys.fx_keys(fx)
        check_keys(spec, allowed, file, scene, idx, diags)
        source = spec.get("source")
        span = tuple(spec["span"]) if "span" in spec else None
        if not check_kinds(spec, allowed, file, scene, idx, diags):
            return BaseLayerSpec(fx, source, span)
        return self._build_layer_spec(fx, spec, source, span)

    def _build_layer_spec(self, fx: str, s: dict, source: str | None, span: tuple | None) -> BaseLayerSpec:
        extra = {k: v for k, v in s.items() if k not in ("fx", "source", "span")}
        if fx == "FX-01":
            bd = tuple(int(v) for v in s["backdrop"]) if "backdrop" in s else None
            return PushLayerSpec(fx, source, span, extra, s.get("picture", ""), float(s.get("dz", 0.03)), float(s["max_zoom"]) if "max_zoom" in s else None, bd)
        if fx == "FX-02":
            bd = tuple(int(v) for v in s["backdrop"]) if "backdrop" in s else None
            return PanLayerSpec(fx, source, span, extra, s.get("camera", ""), s.get("picture", ""), bd)
        if fx == "FX-03":
            return SpotlightLayerSpec(fx, source, span, extra, s.get("camera", ""), self._box(s.get("box", (0, 0, 0, 0))), float(s.get("dim", 0.6)))
        if fx == "FX-04":
            return BracketLayerSpec(fx, source, span, extra, s.get("camera", ""), self._box(s.get("box", (0, 0, 0, 0))), str(s.get("label", "")), bool(s.get("horizontal", True)))
        if fx == "FX-05":
            return LoupeLayerSpec(fx, source, span, extra, s.get("picture", ""), s.get("camera", ""), self._box(s.get("box", (0, 0, 0, 0))))
        if fx == "FX-06":
            bxs = tuple(tuple(float(x) for x in b) for b in s.get("boxes", ())) if "boxes" in s else None
            rw = tuple(float(x) for x in s["real_widths"]) if "real_widths" in s else None
            lb = tuple(str(x) for x in s["labels"]) if "labels" in s else None
            ru = bool(s["reveal_under"]) if "reveal_under" in s else False
            lg = float(s["label_gap"]) if "label_gap" in s else None
            fo = float(s["fade_out"]) if "fade_out" in s else None
            return SplitLayerSpec(fx, source, span, extra, tuple(s.get("pictures", ("", ""))), bxs, rw, lb, ru, float(s.get("slide", 0.6)), float(s.get("push", 0.05)), float(s.get("margin", 1.7)), lg, fo, str(s.get("layout", "rows")), tuple(s.get("marks", ())))
        return self._build_layer_spec_mid(fx, s, source, span, extra)

    def _build_layer_spec_mid(self, fx: str, s: dict, source: str | None, span: tuple | None, extra: dict) -> BaseLayerSpec:
        if fx in ("FX-07", "FX-09", "FX-10"):
            bd = tuple(int(v) for v in s["backdrop"]) if "backdrop" in s else None
            bx = self._box(s["box"]) if "box" in s else None
            opts = tuple(str(x) for x in s["options"]) if "options" in s else None
            y = float(s["y"]) if "y" in s else None
            sz = int(s["size"]) if "size" in s else None
            return CardLayerSpec(fx, source, span, extra, tuple(s.get("lines", ())), s.get("card"), s.get("camera"), bx, bd, s.get("question"), opts, s.get("answer"), y, sz,
                                 float(s["opacity"]) if "opacity" in s else None, tuple(s.get("emphasis", ())))
        if fx == "FX-08":
            m = MapDeclarationSpec(tuple(s["map"].get("layers", ())), tuple(s["map"].get("names", ()))) if "map" in s else None
            pts = tuple((float(x), float(y)) for x, y in s.get("points", ()))
            win = tuple(float(v) for v in s["window"]) if "window" in s else None
            mb = tuple(float(v) for v in s["map_box"]) if "map_box" in s else None
            zf = tuple(float(v) for v in s["zoom_from"]) if "zoom_from" in s else None
            rs = (float(s["route_span"][0]), float(s["route_span"][1])) if "route_span" in s else None
            return JourneyLayerSpec(fx, source, span, extra, m, tuple(s.get("routes", ())), tuple(s.get("stops", ())), pts, s.get("camera", ""), float(s.get("draw_seconds", 2.0)), s.get("style"), win, tuple(s.get("places", ())), tuple(s.get("rivers", ())), str(s.get("border_policy", "none")), str(s.get("fig", "FIG. 1")), str(s.get("title", "")), str(s.get("subtitle", "")), str(s.get("footer", "")), str(s.get("source", "Natural Earth")), mb, str(s.get("route_label", "")), float(s.get("push", 0.0)), zf, rs, bool(s.get("relief", True)))
        if fx == "FX-15":
            return self._build_timeline_spec(fx, s, source, span, extra)
        if fx == "FX-16":
            bxs = tuple(tuple(float(x) for x in b) for b in s.get("boxes", ()))
            fc = tuple(float(x) for x in s["focus"]) if "focus" in s else (0.0, 0.0, 0.0, 0.0)
            col = int(s["columns"]) if "columns" in s else None
            sp = float(s["split"]) if "split" in s else None
            sl = float(s["slide"]) if "slide" in s else None
            ps = float(s["push"]) if "push" in s else None
            mg = float(s["margin"]) if "margin" in s else None
            return GridLayerSpec(fx, source, span, extra, tuple(s.get("pictures", ())), fc, tuple(s.get("cells", ())), bxs, tuple(s.get("labels", ())), s.get("camera", ""), col, sp, sl, ps, mg, s.get("since"))
        if fx == "FX-17":
            return self._build_footage_spec(fx, s, source, span, extra)
        if fx == "FX-18":
            return TrackLayerSpec(fx, source, span, extra, s.get("picture", ""), s.get("camera", ""), tuple(s.get("tracks", ())))
        return self._build_hud_spec(fx, s, source, span, extra)

    def _build_timeline_spec(self, fx: str, s: dict, source: str | None, span: tuple | None, extra: dict) -> TimelineLayerSpec:
        fig = tuple(s["figure"]) if "figure" in s and isinstance(s["figure"], (list, tuple)) else None
        sy = float(s["start_year"]) if "start_year" in s else None
        ey = float(s["end_year"]) if "end_year" in s else None
        sb = s.get("break", s.get("scale_break"))
        return TimelineLayerSpec(fx, source, span, extra, tuple(s.get("entries", ())), fig, s.get("style"), sy, ey,
                                 str(s.get("title", "")), str(s.get("fig", s.get("figure", ""))), str(s.get("subtitle", "")),
                                 str(s.get("footer", "")), tuple(s.get("events", ())), tuple(s.get("dimensions", ())),
                                 tuple(s.get("silences", ())), sb, float(s.get("major_step", 20.0)), float(s.get("minor_step", 5.0)), float(s.get("y", 0.60)))

    def _build_footage_spec(self, fx: str, s: dict, source: str | None, span: tuple | None, extra: dict) -> FootageLayerSpec:
        fd = (float(s["fade"][0]), float(s["fade"][1])) if isinstance(s.get("fade"), (list, tuple)) else ((float(s["fade"]), float(s["fade"])) if "fade" in s else (0.0, 0.0))
        fc = (float(s["focus"][0]), float(s["focus"][1])) if "focus" in s else None
        cr = tuple(float(x) for x in s["crop"]) if "crop" in s else None
        bx = self._box(s["box"]) if "box" in s else None
        rc = self._box(s["rect"]) if "rect" in s else None
        bd = bool(s.get("border", True))
        ps = float(s["push"]) if "push" in s else None
        gr = float(s["grain"]) if "grain" in s else None
        vg = float(s["vignette"]) if "vignette" in s else None
        ft = str(s["fit"]) if "fit" in s else None
        tr = bool(s.get("transparent", False))
        return FootageLayerSpec(fx, source, span, extra, s.get("clip", ""), s.get("mode", "fill"), float(s.get("from", 0.0)), float(s.get("speed", 1.0)), fd, ps, gr, vg, ft, fc, int(s.get("seed", 0)), cr, bx, rc, bd, tr)

    def _build_hud_spec(self, fx: str, s: dict, source: str | None, span: tuple | None, extra: dict) -> BaseLayerSpec:
        if fx == "FX-19":
            x = float(s["x"]) if "x" in s else None
            return SourceTagLayerSpec(fx, source, span, extra, str(s.get("category", "")), str(s.get("text", "")), str(s.get("country", "")), s.get("badge"), float(s.get("y", 0.08)), x, int(s.get("size", 36)), float(s.get("edge", 0.3)), bool(s.get("panel", True)))
        if fx == "FX-20":
            x = float(s["x"]) if "x" in s else None
            return DatelineLayerSpec(fx, source, span, extra, str(s.get("text", "")), float(s.get("y", 0.12)), x, int(s.get("size", 42)), str(s.get("align", "center")))
        if fx == "FX-21":
            fds = tuple((str(a), str(b)) for a, b in s.get("fields", ()))
            bt = float(s["bottom"]) if "bottom" in s else None
            return EndCardLayerSpec(fx, source, span, extra, str(s.get("title", "")), str(s.get("eyebrow", "")), str(s.get("subtitle", "")), fds, str(s.get("museum", "")), str(s.get("credit", "")), str(s.get("promise", "")), str(s.get("follow", "")), bt)
        if fx == "FX-22":
            tp = float(s["top"]) if "top" in s else None
            return ObjectCaptionLayerSpec(fx, source, span, extra, str(s.get("name", "")), tuple(str(x) for x in s.get("lines", ())), tp)
        if fx == "FX-23":
            vw = tuple(float(v) for v in s["view"]) if "view" in s else None
            w = float(s["width"]) if "width" in s else None
            tp = float(s["top"]) if "top" in s else None
            al = str(s["align"]) if "align" in s else None
            return MiniMapLayerSpec(fx, source, span, extra, s.get("camera"), str(s.get("picture", "")), tuple(s["labels"]) if "labels" in s else None, vw, w, tp, al)
        if fx == "FX-24":
            return DocumentHighlightLayerSpec(fx, source, span, extra, str(s.get("camera", "")), tuple(s.get("marks", ())), float(s.get("dim", 0.0)), float(s.get("edge", 0.3)))
        if fx == "FX-25":
            ctr = (float(s["center"][0]), float(s["center"][1])) if "center" in s else (0.5, 0.45)
            col = tuple(int(v) for v in s["colour"]) if "colour" in s else None
            return ArtilleryFlashLayerSpec(fx, source, span, extra, tuple(s.get("bursts", ())), float(s.get("peak", 0.55)), float(s.get("decay", 0.45)), ctr, col, float(s.get("edge", 0.1)))
        return BaseLayerSpec(fx, source, span, extra)

    def _box(self, val) -> tuple[float, float, float, float]:
        return tuple(float(v) for v in val)

    def _parse_title(self, spec: dict | None, scene: str, file: str, diags: list[Diagnostic]) -> TitleSpec | None:
        if not spec:
            return None
        check_keys(spec, scene_keys.TITLE_KEYS, file, scene, None, diags)
        ok = check_kinds(spec, scene_keys.TITLE_KEYS, file, scene, None, diags)
        return TitleSpec(str(spec.get("text", "")), spec.get("at", 0.0), spec.get("until"), int(spec.get("size", 64)) if ok else 64)

    def _parse_sub_override(self, spec: dict | None, scene: str = "", file: str = "", diags: list[Diagnostic] | None = None) -> SubtitleOverrideSpec | None:
        if not spec:
            return None
        ok = True
        if diags is not None:
            check_keys(spec, scene_keys.SUBTITLE_KEYS, file, scene, None, diags)
            ok = check_kinds(spec, scene_keys.SUBTITLE_KEYS, file, scene, None, diags)
        sz = int(spec["size"]) if ok and "size" in spec else None
        bt = float(spec["bottom"]) if ok and "bottom" in spec else None
        ed = float(spec["edge"]) if ok and "edge" in spec else None
        hl = bool(spec["highlight"]) if ok and "highlight" in spec else None
        return SubtitleOverrideSpec(sz, bt, ed, hl)

    def _parse_sfx(self, sfx: dict, idx: int, scene: str, file: str, diags: list[Diagnostic]) -> SfxSpec:
        check_keys(sfx, scene_keys.SFX_KEYS, file, scene, idx, diags)
        ok = check_kinds(sfx, scene_keys.SFX_KEYS, file, scene, idx, diags)
        sid = str(sfx.get("id", ""))
        if not ok:
            return SfxSpec(sid, sfx.get("at", 0.0), sfx.get("until"), None, False, (0.0, 0.0))
        fade = (float(sfx["fade"][0]), float(sfx["fade"][1])) if isinstance(sfx.get("fade"), (list, tuple)) else (float(sfx.get("fade", 0.0)), float(sfx.get("fade", 0.0)))
        sec = float(sfx["seconds"]) if "seconds" in sfx else None
        return SfxSpec(sid, sfx.get("at", 0.0), sfx.get("until"), sec, bool(sfx.get("loop", False)), fade, str(sfx.get("gain_mode", "relative")))

    def _parse_music(self, spec: Any, scene: str, file: str, diags: list[Diagnostic]) -> list[SceneMusicSpec]:
        if not spec:
            return []
        items = spec if isinstance(spec, list) else [spec]
        out: list[SceneMusicSpec] = []
        for m in items:
            check_keys(m, scene_keys.MUSIC_KEYS, file, scene, None, diags)
            if not check_kinds(m, scene_keys.MUSIC_KEYS, file, scene, None, diags):
                out.append(SceneMusicSpec(str(m.get("id", "")), None, m.get("from", 0.0), m.get("until", "end"), (1.5, 1.5), False))
                continue
            fade = (float(m["fade"][0]), float(m["fade"][1])) if isinstance(m.get("fade"), (list, tuple)) else (float(m.get("fade", 1.5)), float(m.get("fade", 1.5)))
            below = float(m["below_db"]) if "below_db" in m else None
            out.append(SceneMusicSpec(str(m.get("id", "")), below, m.get("from", 0.0), m.get("until", "end"), fade, bool(m.get("continue", False))))
        return out

    def _parse_join(self, spec: dict | None, file: str, diags: list[Diagnostic]) -> JoinSpec | None:
        return JoinSpec(canonical_fx(spec["fx"]), float(spec["seconds"]), tuple(int(v) for v in spec["floor"]) if spec.get("floor") else None) if spec and "fx" in spec else None

    def _parse_loudness(self, spec: dict | None, file: str, diags: list[Diagnostic]) -> LoudnessSpec | None:
        if not spec or "lufs" not in spec:
            return None
        lufs = float(spec["lufs"])
        if not -70 <= lufs <= 0:
            diags.append(Diagnostic("error", file, None, None, "loudness", f"loudness {lufs} is out of range", "write lufs between -70 and 0"))
        tp = float(spec["true_peak_db"]) if "true_peak_db" in spec else None
        if tp is not None and tp > 0:
            diags.append(Diagnostic("error", file, None, None, "loudness", f"true peak {tp} is out of range", "write true peak at or below 0 dBTP"))
        return LoudnessSpec(lufs, tp)

    def _parse_sound_levels(self, levels: dict, file: str, diags: list[Diagnostic]) -> dict[str, SoundLevelSpec]:
        out = {}
        for k, v in levels.items():
            if isinstance(v, (list, tuple)):
                out[k] = SoundLevelSpec(float(v[0]), float(v[1]) if len(v) > 1 else None)
            else:
                out[k] = SoundLevelSpec(float(v))
        return out

    def _report_diagnostics(self, diags: list[Diagnostic], reporter: Reporter | None, file: str) -> None:
        errors = [d for d in diags if d.severity == "error"]
        warnings = [d for d in diags if d.severity == "warning"]
        if reporter is not None:
            for w in warnings:
                loc = f"scene {w.scene}" if w.scene else file
                reporter.warn(f"{loc}: {w.message} ({w.fix})")
        if errors:
            lines = []
            for d in errors:
                loc = d.scene or d.file
                if d.file != file:
                    loc = f"{d.file}: {loc}"
                if d.entry_index is not None:
                    loc = f"{loc}[layer {d.entry_index}]"
                if d.key:
                    loc = f"{loc} (key '{d.key}')"
                lines.append(f"{loc}: {d.message} (fix: {d.fix})")
            raise VidkitError(f"errors found in scene file:\n  - " + "\n  - ".join(lines), file=file)
