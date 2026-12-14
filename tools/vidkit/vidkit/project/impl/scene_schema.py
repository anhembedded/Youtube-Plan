"""Generate JSON Schemas and key documentation from `scene_keys` (D-178, VK-98)."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..models.fx_names import FX_NAMES
from ..models.scene_keys import (
    CAMERA_KEY_KEYS,
    CAMERA_KEYS,
    COMMON_LAYER_KEYS,
    FX_KEYS,
    KINDS,
    MUSIC_KEYS,
    SCENE_KEYS,
    SFX_KEYS,
    SUBTITLE_KEYS,
    TITLE_KEYS,
    TOP_KEYS,
    KeySpec,
    fx_keys,
)

__all__ = [
    "describe_markdown",
    "describe_text",
    "kind_schema",
    "scene_file_schema",
    "scene_schema",
]


def _lang_wrapper() -> dict:
    return {
        "type": "object",
        "required": ["$lang"],
        "properties": {"$lang": {"type": "object"}},
        "additionalProperties": False,
    }


def kind_schema(kind: str) -> dict:
    """Return the JSON Schema fragment for a `scene_keys.KINDS` type.

    >>> kind_schema("integer")["anyOf"][0]["type"]
    'integer'
    """
    if kind not in KINDS:
        raise ValueError(f"unknown kind: {kind!r}")
    if kind == "any":
        return {}
    base_map = {
        "string": {"type": "string"},
        "integer": {"type": "integer"},
        "number": {"type": "number"},
        "bool": {"type": "boolean"},
        "list": {"type": "array"},
        "object": {"type": "object"},
        "moment": {"anyOf": [{"type": "number"}, {"type": "string"}, {"type": "object"}]},
        "span": {"anyOf": [{"type": "array", "minItems": 2, "maxItems": 2}, {"type": "object"}]},
        "box": {"anyOf": [{"type": "array", "items": {"type": "number"}, "minItems": 4, "maxItems": 4}, {"type": "object"}]},
        "point": {"anyOf": [{"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2}, {"type": "object"}]},
        "rgb": {"anyOf": [{"type": "string"}, {"type": "array", "items": {"type": "number"}, "minItems": 3, "maxItems": 4}]},
    }
    base = base_map[kind]
    if "anyOf" in base:
        return {"anyOf": [*base["anyOf"], _lang_wrapper()]}
    return {"anyOf": [base, _lang_wrapper()]}


def _key_to_schema(spec: KeySpec) -> dict:
    schema = kind_schema(spec.kind)
    if spec.choices:
        schema = {"anyOf": [{"enum": list(spec.choices)}, _lang_wrapper()]}
    out = dict(schema)
    out["description"] = spec.doc
    if spec.default is not None:
        out["default"] = list(spec.default) if isinstance(spec.default, tuple) else spec.default
    return out


def _object_schema(specs: tuple[KeySpec, ...], extra_props: dict[str, dict] | None = None, required: list[str] | None = None) -> dict:
    props = {s.name: _key_to_schema(s) for s in specs}
    if extra_props:
        props.update(extra_props)
    out: dict = {"type": "object", "properties": props}
    if required:
        out["required"] = required
    return out


def _layer_schema() -> dict:
    common = {s.name: _key_to_schema(s) for s in COMMON_LAYER_KEYS}
    names = {code: name for name, code in FX_NAMES}
    common["fx"] = {"enum": sorted({*(code for code, _ in FX_KEYS), *(names[c] for c, _ in FX_KEYS if c in names)}), "description": "Tên hoặc mã hiệu ứng hình ảnh."}
    branches = [
        {
            "if": {"properties": {"fx": {"enum": [code, names[code]] if code in names else [code]}}, "required": ["fx"]},
            "then": {"properties": {s.name: _key_to_schema(s) for s in fx_keys(code)}},
        }
        for code, _ in sorted(FX_KEYS)
    ]
    return {"type": "object", "required": ["fx"], "properties": common, "allOf": branches}


def scene_schema() -> dict:
    """Return the standalone JSON Schema (Draft 2020-12) for a single scene object.

    >>> scene_schema()["$schema"]
    'https://json-schema.org/draft/2020-12/schema'
    """
    cam_key_schema = _object_schema(CAMERA_KEY_KEYS)
    cam_schema = _object_schema(CAMERA_KEYS, {"keys": {"anyOf": [{"type": "array", "items": cam_key_schema}, _lang_wrapper()]}})
    sfx_item = _object_schema(SFX_KEYS)
    music_item = _object_schema(MUSIC_KEYS)
    extra = {
        "cameras": {"type": "object", "additionalProperties": cam_schema},
        "layers": {"type": "array", "items": _layer_schema()},
        "title": _object_schema(TITLE_KEYS),
        "subtitle": _object_schema(SUBTITLE_KEYS),
        "sfx": {"type": "array", "items": sfx_item},
        "music": {"anyOf": [music_item, {"type": "array", "items": music_item}, {"type": "boolean"}]},
    }
    schema = _object_schema(SCENE_KEYS, extra)
    schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    schema["title"] = "vidkit scene"
    return schema


def scene_file_schema() -> dict:
    """Return the standalone JSON Schema (Draft 2020-12) for `scenes.json`.

    >>> scene_file_schema()["title"]
    'vidkit scenes.json'
    """
    scene_entry = dict(scene_schema())
    scene_entry.pop("$schema", None)
    scene_entry.pop("title", None)
    include_entry = {
        "type": "object",
        "required": ["include"],
        "properties": {
            "include": {"type": "string", "description": "Đường dẫn tương đối tới tệp cảnh con."},
            "comment": {"description": "Ghi chú tự do cho người đọc, bộ kiểm bỏ qua."},
        },
    }
    schema = _object_schema(
        TOP_KEYS,
        {"scenes": {"type": "array", "items": {"anyOf": [scene_entry, include_entry]}}},
        required=["scenes"],
    )
    schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    schema["title"] = "vidkit scenes.json"
    return schema


def _sections() -> dict[str, tuple[str, tuple[KeySpec, ...]]]:
    return {
        "top": ("Khóa cấp cao nhất (`scenes.json`)", TOP_KEYS),
        "scene": ("Khóa một cảnh (`scene`)", SCENE_KEYS),
        "camera": ("Khóa camera (`cameras.<tên>`)", CAMERA_KEYS),
        "camera-key": ("Khóa điểm dừng camera (`cameras.<tên>.keys[]`)", CAMERA_KEY_KEYS),
        "title": ("Khóa tiêu đề cảnh (`title`)", TITLE_KEYS),
        "subtitle": ("Khóa kiểu phụ đề cảnh (`subtitle`)", SUBTITLE_KEYS),
        "sfx": ("Khóa tiếng động (`sfx[]`)", SFX_KEYS),
        "music": ("Khóa nhạc nền (`music`)", MUSIC_KEYS),
        "layer": ("Khóa chung của mọi lớp (`layers[]`)", COMMON_LAYER_KEYS),
    }


def _spec_row(s: KeySpec) -> str:
    default = "—" if s.default is None else f"`{s.default}`"
    choices = "" if not s.choices else f" (chọn: {', '.join(f'`{c}`' for c in s.choices)})"
    unit = f" Đơn vị: {s.unit}." if s.unit else ""
    return f"| `{s.name}` | `{s.kind}` | {default} | {s.doc}{choices}{unit} |"


def _table_lines(heading: str, specs: tuple[KeySpec, ...]) -> list[str]:
    lines = [f"## {heading}", "", "| Khóa | Kiểu | Mặc định | Mô tả |", "|---|---|---|---|"]
    lines.extend(_spec_row(s) for s in specs)
    lines.append("")
    return lines


def describe_markdown() -> str:
    """Render `tools/vidkit/docs/fx/KEYS.md` from `scene_keys.py`.

    >>> "## Khóa cấp cao nhất" in describe_markdown()
    True
    """
    lines = [
        "# Từ điển khóa của một lớp (`layer` trong `timeline.json`)",
        "",
        "Tệp được sinh tự động từ `vidkit.project.models.scene_keys` (`python -m vidkit video-describe --write-docs`, D-178, VK-98). Không sửa tay.",
        "",
        "Chỉ hai nhóm bảng áp dụng cho `timeline.json` (D-213): **Khóa chung của mọi lớp** và các bảng **Hiệu ứng**; mọi giờ trong một lớp là giây tính từ đầu clip chứa nó "
        "(`docs/modules/timeline.md` §4.1, §4.6) và mốc `{\"say\": ...}` không dùng được (chỉ nhận số và `\"end\"`). Các bảng còn lại (khóa cấp cao nhất, cảnh, camera, tiêu đề, phụ đề, "
        "tiếng động, nhạc nền) là của tệp `scenes.json` cũ, đã gỡ; giữ để tra cứu.",
        "",
    ]
    for title, specs in _sections().values():
        lines.extend(_table_lines(title, specs))
    for code, _ in sorted(FX_KEYS):
        lines.extend(_table_lines(f"Hiệu ứng `{code}`", fx_keys(code)))
    return "\n".join(lines)


def _spec_dicts(specs: tuple[KeySpec, ...]) -> list[dict]:
    return [
        {"name": s.name, "kind": s.kind, "default": s.default, "choices": list(s.choices), "doc": s.doc, "unit": s.unit}
        for s in specs
    ]


def describe_text(target: str | None = None, all_keys: bool = False) -> tuple[str, dict]:
    """Return `(human_text, json_data)` for `video-describe` (section, `FX-nn`, `--all`, or index).

    >>> text, data = describe_text("FX-01"); "picture" in text and data["target"] == "FX-01"
    True
    """
    secs = _sections()
    fx_codes = sorted(code for code, _ in FX_KEYS)
    if all_keys:
        blocks = [describe_text(s)[0] for s in secs] + [describe_text(c)[0] for c in fx_codes]
        payload = {"sections": {s: _spec_dicts(secs[s][1]) for s in secs}, "effects": {c: _spec_dicts(fx_keys(c)) for c in fx_codes}}
        return "\n\n".join(blocks), payload
    if target is None:
        sec_names = list(secs.keys())
        lines = ["Sections: " + ", ".join(sec_names), "Effects: " + ", ".join(fx_codes)]
        return "\n".join(lines), {"sections": sec_names, "effects": fx_codes}
    key = target.strip()
    low = key.lower()
    up = key.upper()
    if low in secs:
        title, specs = secs[low]
        lines = [f"{low}: {title}", *[f"  {s.name} ({s.kind}{', ' + s.unit if s.unit else ''}): {s.doc}" for s in specs]]
        return "\n".join(lines), {"target": low, "title": title, "keys": _spec_dicts(specs)}
    up = next((code for name, code in FX_NAMES if name.upper() == up), up)
    code = next((c for c in fx_codes if c.upper() == up), None)
    if code is not None:
        up = code
        specs = fx_keys(up)
        lines = [f"{up} (plus common layer keys):", *[f"  {s.name} ({s.kind}{', ' + s.unit if s.unit else ''}): {s.doc}" for s in specs]]
        return "\n".join(lines), {"target": up, "keys": _spec_dicts(specs), "common_layer_keys": _spec_dicts(COMMON_LAYER_KEYS)}
    known = ", ".join([*secs.keys(), *fx_codes])
    raise VidkitError(f"unknown describe target {target!r}", fix=f"choose one of: {known}")
