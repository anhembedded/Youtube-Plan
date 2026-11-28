"""Resolves and validates declarative `motions` entries using NichePack tokens (VK-91, VK-92)."""
from __future__ import annotations

import dataclasses
import math
from pathlib import Path

from vidkit.audio import SceneSpan
from vidkit.core import MotionCache, VidkitError
from vidkit.media import LazyMotionFootageClip

from ..contracts.video_builder import MomentResolver
from ..models.niche_pack import NichePack
from ..models.scene_model import SceneFileSpec
from ..models.video_project import VideoProject
from .repo_root import find_repo_root

__all__ = ["MAP_MOTION_COMPONENTS", "open_motion_clip", "resolve_project_motions", "serialize_pack_tokens"]

MAP_MOTION_COMPONENTS = ("HistoricalMap", "TerrainMap")
ALLOWED_MOTION_KEYS = ("component", "alpha", "seconds", "props", "assets")
ALLOWED_ALPHA_MODES = ("opaque", "straight_rgba")


def serialize_pack_tokens(pack: NichePack) -> dict:
    """Plain JSON-serializable theme, typography and subtitle tokens from `pack` (single source of truth, VK-91).

    >>> serialize_pack_tokens(NichePack("AMN-8"))["name"]
    'AMN-8'
    """
    raw_theme = dataclasses.asdict(pack.theme)
    theme_json = {k: list(v) if isinstance(v, tuple) else v for k, v in raw_theme.items()}
    return {
        "name": pack.name, "font_family": pack.font_family, "fonts": dict(pack.fonts), "theme": theme_json,
        "subtitles": {"size": pack.subtitles.size, "bottom": pack.subtitles.bottom, "edge": pack.subtitles.edge, "highlight": pack.subtitles.highlight},
    }


def _check_lon_lat(lon: object, lat: object, ctx: str, file: str) -> tuple[float, float]:
    if not isinstance(lon, (int, float)) or not isinstance(lat, (int, float)) or not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise VidkitError(f"{ctx} has out-of-range coordinates [{lon!r}, {lat!r}]", file=file, fix="use [lon, lat] within [-180..180, -90..90]")
    return float(lon), float(lat)


def _validate_map_props(va: str, props: object, file: str) -> None:
    if not isinstance(props, dict) or not isinstance(props.get("window"), (list, tuple)) or len(props["window"]) != 4:
        raise VidkitError(f"motions[{va!r}] HistoricalMap requires props.window = [lon0, lon1, lat0, lat1]", file=file, fix="provide 4 finite degree bounds")
    lon0, lon1, lat0, lat1 = (float(v) for v in props["window"])
    if not (-180 <= lon0 < lon1 <= 180 and -90 <= lat0 < lat1 <= 90):
        raise VidkitError(f"motions[{va!r}] window {props['window']!r} is invalid", file=file, fix="ensure lon0 < lon1 and lat0 < lat1 in [-180..180, -90..90]")
    routes, stops = props.get("routes"), props.get("stops")
    if not isinstance(routes, list) or not routes or not isinstance(stops, list) or not stops:
        raise VidkitError(f"motions[{va!r}] HistoricalMap requires non-empty props.routes and props.stops", file=file, fix="list at least one route and one hub stop")
    for r in routes:
        pts = r.get("points") if isinstance(r, dict) else None
        if not isinstance(pts, list) or len(pts) < 2:
            raise VidkitError(f"motions[{va!r}] route requires >= 2 [lon, lat] points", file=file, fix="add at least 2 points to each route")
        for pt in pts:
            _check_lon_lat(pt[0], pt[1], f"motions[{va!r}] route point", file)
    for s in stops:
        if not isinstance(s, dict):
            raise VidkitError(f"motions[{va!r}] stop must be an object", file=file, fix="provide {'id', 'lon', 'lat', 'name'}")
        _check_lon_lat(s.get("lon"), s.get("lat"), f"motions[{va!r}] stop {s.get('id', '')!r}", file)
    for z in props.get("zones", ()):
        if not isinstance(z, dict) or float(z.get("radiusDeg", 0)) <= 0:
            raise VidkitError(f"motions[{va!r}] zone requires radiusDeg > 0", file=file, fix="set positive radiusDeg")
        _check_lon_lat(z.get("lon"), z.get("lat"), f"motions[{va!r}] zone", file)


def _infer_seconds(va: str, spec: SceneFileSpec, spans: dict[str, SceneSpan], resolver: MomentResolver, fps: int, file: str) -> float:
    best = 0.0
    for s in spec.scenes:
        if s.name not in spans:
            continue
        s_len = spans[s.name].end - spans[s.name].start
        for layer in s.layers:
            if layer.fx == "FX-17" and getattr(layer, "clip", "") == va:
                t0, t1 = (0.0, s_len + 1.0) if layer.span is None else (resolver.at(s.name, layer.span[0]), resolver.at(s.name, layer.span[1]))
                best = max(best, float(getattr(layer, "from_sec", 0.0)) + max(0.0, t1 - t0) * float(getattr(layer, "speed", 1.0)) + 2.0 / max(1, fps))
    if best <= 0:
        raise VidkitError(f"motion {va!r} has no explicit `seconds` and is not referenced by any FX-17 span", file=file, fix="add `seconds` or reference in FX-17")
    return best


def _clamp_box(x0: float, y0: float, x1: float, y1: float) -> list[float]:
    cx0, cy0 = max(0.005, min(0.985, x0)), max(0.005, min(0.985, y0))
    return [round(cx0, 4), round(cy0, 4), round(max(cx0 + 0.01, min(0.995, x1)), 4), round(max(cy0 + 0.01, min(0.995, y1)), 4)]


def _loc_text(val: object, lang: str) -> str:
    if isinstance(val, dict):
        short = lang.lower().split("-")[0]
        return str(val.get(lang) or val.get(short) or val.get("en") or next(iter(val.values()), ""))
    return str(val or "")


def _compute_map_boxes(props: dict, w: int, h: int, lang: str) -> list[dict]:
    lb = props.get("legendBox", [0.695, 0.685, 0.966, 0.895])
    boxes = [
        {"id": "title_cartouche", "role": "title", "box": _clamp_box(0.036, 0.048, 0.375, 0.215)},
        {"id": "compass_scale", "role": "ornament", "box": _clamp_box(0.825, 0.052, 0.968, 0.125)},
        {"id": "legend_box", "role": "legend", "box": _clamp_box(*lb)},
    ]
    lon0, lon1, lat0, lat1 = (float(v) for v in props["window"])
    k = w / 1920.0
    margin = round(18 * k)
    mid_lon, mid_lat = (lon0 + lon1) / 2.0, (lat0 + lat1) / 2.0
    cos_phi = math.cos(math.radians(mid_lat))
    scale = min((w - 2 * margin) / (math.radians(lon1 - lon0) * cos_phi), (h - 2 * margin) / math.radians(lat1 - lat0))
    zoom = 1.0 + float(props.get("cameraPush", 0.028))
    for s in props["stops"]:
        px = w / 2.0 + math.radians(float(s["lon"]) - mid_lon) * cos_phi * scale
        py = h / 2.0 - math.radians(float(s["lat"]) - mid_lat) * scale
        px, py = (px - w * 0.54) * zoom + w * 0.54, (py - h * 0.48) * zoom + h * 0.48
        ox, oy = s.get("labelOffset", [0, -34])
        cx, ly = px + ox * k, py + oy * k
        hw = max(62.0, len(_loc_text(s["name"], lang)) * 7.2) * k
        x0 = cx if s.get("align") == "left" else (cx - 2 * hw if s.get("align") == "right" else cx - hw)
        note_text = _loc_text(s.get("note"), lang)
        note_lines = len(note_text.split("\n")) if note_text else 0
        bot = ly + (24 + (20 if s.get("subname") else 0) + note_lines * 18) * k
        boxes.append({"id": f"stop_{s.get('id', len(boxes))}", "role": "label", "box": _clamp_box(x0 / w, (ly - 20 * k) / h, (x0 + 2 * hw) / w, bot / h)})
    return boxes


def _resource_info(project: VideoProject, pack: NichePack) -> tuple[dict[str, str], dict[str, str]]:
    dirs: dict[str, str] = {"assets": Path(project.images).resolve().as_posix()}
    files: dict[str, str] = {}
    if pack.niche_dir is not None and Path(pack.niche_dir).is_dir():
        ndir = Path(pack.niche_dir).resolve()
        dirs["niche"] = ndir.as_posix()
        va_dir = ndir / "Channel" / "visual-assets"
        if va_dir.is_dir():
            for fp in sorted(va_dir.rglob("*.png")):
                files[f"niche_{fp.relative_to(va_dir).as_posix()}"] = fp.resolve().as_posix()
    try:
        repo = find_repo_root(Path(project.folder))
    except VidkitError:
        repo = None
    if repo is not None:
        fdir, gdir = repo / "Docs" / "Resources" / "Fonts", repo / "tools" / "vidkit" / "cache" / "natural_earth"
        if fdir.is_dir():
            dirs["fonts"] = fdir.resolve().as_posix()
            for role, fn in pack.fonts.items():
                fp = fdir / fn
                if fp.is_file():
                    files[f"font_{role}"] = fp.resolve().as_posix()
        if gdir.is_dir():
            dirs["gis"] = gdir.resolve().as_posix()
            for fn in ("ne_50m_land.geojson", "ne_50m_lakes.geojson", "ne_50m_rivers_lake_centerlines.geojson", "ne_50m_admin_0_boundary_lines_land.geojson", "ne_50m_sr_eurasia.png"):
                gp = gdir / fn
                if gp.is_file():
                    files[f"gis_{fn}"] = gp.resolve().as_posix()
    return dirs, files


def open_motion_clip(va: str, start: float, seconds: float, scope) -> LazyMotionFootageClip:
    """Create a LazyMotionFootageClip slice for `motions[va]` (`start` to `start + seconds`).

    >>> open_motion_clip.__name__
    'open_motion_clip'
    """
    req = scope.motions[va]
    first_idx = int(round(start * req["fps"]))
    count = max(1, min(req["frames"] - first_idx, int(round((seconds + 1.0 / scope.fps) * req["fps"]))))
    return LazyMotionFootageClip(scope.motion_cache, req, first_idx, count)


def resolve_project_motions(
    spec: SceneFileSpec, project: VideoProject, spans: dict[str, SceneSpan],
    resolver: MomentResolver, pack: NichePack, motion_cache: MotionCache | None, file: str,
) -> dict[str, dict]:
    """Validate `spec.motions` fail-fast and build deterministic request payloads (lazy PNG rendering, VK-91).

    >>> resolve_project_motions(SceneFileSpec(), None, {}, None, NichePack("N"), None, "scenes.json")
    {}
    """
    if not spec.motions:
        return {}
    if motion_cache is None:
        raise VidkitError("the scene file defines `motions`, which requires a configured MotionCache", file=file,
                          fix="wire ContentAddressedMotionCache in ProjectVideoBuilder / compose_video")
    tokens = serialize_pack_tokens(pack)
    res_dirs, res_files = _resource_info(project, pack)
    out: dict[str, dict] = {}
    for va, mspec in spec.motions.items():
        if not isinstance(mspec, dict) or not str(mspec.get("component", "")).strip():
            raise VidkitError(f"motions[{va!r}] must be an object with non-empty `component`", file=file, fix='write {"component": "HistoricalMap", "props": {...}}')
        if sorted(set(mspec) - set(ALLOWED_MOTION_KEYS)):
            raise VidkitError(f"motions[{va!r}] has unknown keys", file=file, fix=f"allowed keys: {', '.join(ALLOWED_MOTION_KEYS)}")
        alpha = str(mspec.get("alpha", "opaque"))
        if alpha not in ALLOWED_ALPHA_MODES:
            raise VidkitError(f"motions[{va!r}] invalid alpha {alpha!r}", file=file, fix="use 'opaque' or 'straight_rgba'")
        if "seconds" in mspec and float(mspec["seconds"]) <= 0:
            raise VidkitError(f"motions[{va!r}] seconds must be > 0, got {mspec['seconds']!r}", file=file, fix="use positive seconds or omit to infer from FX-17 span")
        comp, props = str(mspec["component"]), dict(mspec.get("props", {}))
        if comp in MAP_MOTION_COMPONENTS:
            _validate_map_props(va, props, file)
        secs = float(mspec["seconds"]) if "seconds" in mspec else _infer_seconds(va, spec, spans, resolver, project.fps, file)
        assets = {str(k): str((Path(project.images) / str(rel)).resolve()) for k, rel in dict(mspec.get("assets", {})).items()}
        boxes = _compute_map_boxes(props, project.width, project.height, project.lang) if comp in MAP_MOTION_COMPONENTS else []
        out[va] = {
            "component": comp, "alpha": alpha, "width": project.width, "height": project.height,
            "fps": float(project.fps), "frames": max(1, int(round(secs * project.fps))), "lang": project.lang,
            "props": props, "theme_pack": tokens, "assets": assets,
            "resource_dirs": res_dirs, "resource_files": res_files, "layout_boxes": boxes,
        }
    return out
