"""Resolve `{"include": "..."}` scene entries and collect child scene files (D-178, VK-99)."""
from __future__ import annotations

import json
from pathlib import Path

from vidkit.core import VidkitError

__all__ = ["include_files", "resolve_includes", "scene_pointer"]


def _has_lang_include(node: object) -> bool:
    if isinstance(node, dict):
        if "$lang" in node and isinstance(node["$lang"], dict):
            for v in node["$lang"].values():
                if _contains_include(v):
                    return True
        return any(_has_lang_include(v) for v in node.values())
    if isinstance(node, list):
        return any(_has_lang_include(v) for v in node)
    return False


def _contains_include(node: object) -> bool:
    if isinstance(node, dict):
        return "include" in node or any(_contains_include(v) for v in node.values())
    if isinstance(node, list):
        return any(_contains_include(v) for v in node)
    return False


def _child_path(rel: object, main: Path) -> Path:
    if not isinstance(rel, str) or not rel.strip():
        raise VidkitError("`include` must be a relative path string", file=str(main), fix='write {"include": "scenes/SC-1.json"}')
    if rel.startswith("/") or (len(rel) > 1 and rel[1] == ":") or "\\" in rel or ".." in Path(rel).parts:
        raise VidkitError(f"include path {rel!r} must stay inside {main.parent}", file=str(main), fix="use a relative forward-slash path inside the scene folder")
    base = main.parent.resolve()
    child = (main.parent / rel).resolve()
    if not child.is_relative_to(base) or child == main.resolve():
        raise VidkitError(f"include path {rel!r} escapes {main.parent}", file=str(main), fix="keep included files inside the project folder")
    return child


def _load_child(child: Path) -> tuple[list[dict], bool]:
    if not child.is_file():
        raise VidkitError(f"included scene file does not exist: {child}", file=str(child), fix="create the included scene file or fix the `include` path")
    try:
        data = json.loads(child.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise VidkitError(f"included scene file is not valid JSON: {e.msg} at line {e.lineno}", file=str(child), fix="fix the JSON syntax") from e
    items = data if isinstance(data, list) else ([data] if isinstance(data, dict) else None)
    if items is None or not all(isinstance(x, dict) for x in items):
        raise VidkitError("included scene file must hold a scene object or a list of scene objects", file=str(child), fix="write a JSON object or array of objects")
    for item in items:
        if "include" in item:
            raise VidkitError("nested `include` is not allowed inside an included scene file", file=str(child), fix="put scenes directly in the included file")
    return items, isinstance(data, list)


def scene_pointer(position: tuple[int, str]) -> str:
    """JSON Pointer (RFC 6901) of a scene in the file that holds it: `/scenes/<i>` in the main file, `/<i>` in an included list, empty for an included object.

    >>> [scene_pointer(p) for p in ((2, "main"), (0, "list"), (0, "object"))]
    ['/scenes/2', '/0', '']
    """
    index, kind = position
    return {"main": f"/scenes/{index}", "list": f"/{index}"}.get(kind, "")


def resolve_includes(raw: dict, main: Path) -> tuple[dict, tuple[Path, ...], tuple[tuple[int, str], ...]]:
    """Expand `{"include": "..."}` items in `raw["scenes"]` and return `(merged_raw, (origin_path, ...), ((index, kind), ...))`, both tuples indexed by scene; `kind` is `main` (index in `scenes`),
    `list` (index in an included list) or `object` (an included file holding one scene).

    >>> resolve_includes({"scenes": [{"name": "SC-1"}]}, Path("scenes.json"))[0]["scenes"][0]["name"]
    'SC-1'
    """
    if not isinstance(raw, dict):
        raise VidkitError("the scene file must hold a JSON object", file=str(main), fix='write {"pictures": {...}, "scenes": [...]}')
    scenes_raw = raw.get("scenes")
    if not isinstance(scenes_raw, list):
        return raw, (), ()
    if _has_lang_include(scenes_raw):
        raise VidkitError("`include` cannot appear inside `$lang`", file=str(main), fix="put `$lang` inside the included scene file instead")
    merged_scenes: list = []
    origins: list[Path] = []
    positions: list[tuple[int, str]] = []
    for at, entry in enumerate(scenes_raw):
        if isinstance(entry, dict) and "include" in entry:
            extra_keys = set(entry) - {"include", "comment"}
            if extra_keys:
                raise VidkitError(f"extra keys {sorted(extra_keys)} next to `include`", file=str(main), fix="keep only `include` (and optional `comment`)")
            child = _child_path(entry["include"], main)
            items, is_list = _load_child(child)
            for k, item in enumerate(items):
                merged_scenes.append(item)
                origins.append(child)
                positions.append((k, "list") if is_list else (0, "object"))
        else:
            merged_scenes.append(entry)
            origins.append(main)
            positions.append((at, "main"))
    return {**raw, "scenes": merged_scenes}, tuple(origins), tuple(positions)


def include_files(main: Path) -> tuple[tuple[str, Path], ...]:
    """Return `((rel_path, resolved_child_path), ...)` for manifest hashing without raising on missing/bad files.

    >>> include_files(Path("nonexistent_scenes.json"))
    ()
    """
    try:
        raw = json.loads(Path(main).read_text(encoding="utf-8"))
        scenes_raw = raw.get("scenes")
        if not isinstance(scenes_raw, list):
            return ()
        out: list[tuple[str, Path]] = []
        for entry in scenes_raw:
            if isinstance(entry, dict) and isinstance(entry.get("include"), str):
                rel = entry["include"]
                out.append((rel, (Path(main).parent / rel).resolve()))
        return tuple(out)
    except Exception:
        return ()
