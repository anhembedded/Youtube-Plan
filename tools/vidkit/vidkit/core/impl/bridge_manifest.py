"""Stateless schema validator for renderer-independent `bridge-manifest.json` payloads (VK-91)."""
from __future__ import annotations

from ..models.errors import VidkitError

__all__ = ["ALPHA_MODES", "COLOR_SPACES", "validate_bridge_manifest"]

ALPHA_MODES = ("opaque", "straight_rgba")
COLOR_SPACES = ("srgb_bt709",)


def _check_box_entry(entry: object, idx: int, file: str | None) -> dict:
    if not isinstance(entry, dict) or "id" not in entry or "box" not in entry:
        raise VidkitError(f"layout_boxes[{idx}] must have 'id' and 'box'", file=file, fix="export {'id': 'title', 'role': 'title', 'box': [x0, y0, x1, y1]}")
    box = entry["box"]
    if not isinstance(box, (list, tuple)) or len(box) != 4:
        raise VidkitError(f"layout_boxes[{idx}]['box'] must have 4 numbers", file=file, fix="write [x0, y0, x1, y1] normalized in 0..1")
    try:
        x0, y0, x1, y1 = (float(v) for v in box)
    except (TypeError, ValueError) as exc:
        raise VidkitError(f"layout_boxes[{idx}]['box'] must contain numbers", file=file, fix="write [x0, y0, x1, y1] floats in 0..1") from exc
    if not (0.0 <= x0 < x1 <= 1.0 and 0.0 <= y0 < y1 <= 1.0):
        raise VidkitError(f"layout_boxes[{idx}]['box'] {box!r} must satisfy 0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1", file=file, fix="clamp exported layout boxes to normalized 0..1 bounds")
    return {"id": str(entry["id"]), "role": str(entry.get("role", "label")), "box": [x0, y0, x1, y1]}


def validate_bridge_manifest(data: object, file: str | None = None) -> dict:
    """Validate a renderer-independent `bridge-manifest.json` dictionary and fail fast on invalid fields.

    >>> m = validate_bridge_manifest({"schema_version": 1, "renderer": "remotion", "component": "HistoricalMap", "component_version": "1.0.0", "fps": 30.0, "width": 64, "height": 36, "frame_index_base": 0, "frames": 30, "duration_seconds": 1.0, "alpha": "straight_rgba", "color_space": "srgb_bt709"})
    >>> (m["frame_index_base"], m["alpha"])
    (0, 'straight_rgba')
    """
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise VidkitError("bridge manifest must be an object with schema_version 1", file=file, fix="re-render sequence with schema_version=1")
    for key in ("renderer", "component", "component_version"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise VidkitError(f"bridge manifest missing non-empty {key!r}", file=file, fix=f"include {key!r} in bridge-manifest.json")
    if data.get("frame_index_base") != 0:
        raise VidkitError(f"bridge manifest frame_index_base must be 0, got {data.get('frame_index_base')!r}", file=file, fix="export 0-based PNG sequence starting at 000000.png")
    if data.get("alpha") not in ALPHA_MODES:
        raise VidkitError(f"bridge manifest alpha must be one of {ALPHA_MODES}, got {data.get('alpha')!r}", file=file, fix="use 'opaque' or 'straight_rgba'")
    if data.get("color_space") not in COLOR_SPACES:
        raise VidkitError(f"bridge manifest color_space must be 'srgb_bt709', got {data.get('color_space')!r}", file=file, fix="render 8-bit sRGB / BT.709 PNG frames")
    try:
        fps, width, height, frames = float(data.get("fps", 0)), int(data.get("width", 0)), int(data.get("height", 0)), int(data.get("frames", 0))
        dur = float(data.get("duration_seconds", 0.0))
    except (TypeError, ValueError) as exc:
        raise VidkitError("bridge manifest numeric fields (fps, width, height, frames, duration_seconds) must be numbers", file=file, fix="write numeric fps/width/height/frames/duration_seconds") from exc
    if fps <= 0 or width < 2 or height < 2 or frames < 1:
        raise VidkitError(f"bridge manifest invalid dimensions/rate: {width}x{height} @ {fps} fps, {frames} frames", file=file, fix="use positive fps, width/height >= 2 and frames >= 1")
    if abs(dur - frames / fps) > max(0.01, 1.5 / fps):
        raise VidkitError(f"bridge manifest duration_seconds {dur} disagrees with {frames} frames at {fps} fps", file=file, fix="set duration_seconds = frames / fps")
    boxes = [_check_box_entry(b, i, file) for i, b in enumerate(data.get("layout_boxes", ()))]
    return {**data, "fps": fps, "width": width, "height": height, "frames": frames, "duration_seconds": dur, "layout_boxes": boxes}
