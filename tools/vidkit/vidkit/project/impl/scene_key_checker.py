"""Unknown-key and value-kind checks driven by the scene key catalogue (D-178, VK-98)."""
from __future__ import annotations

import difflib
from typing import Any

from ..models.scene_keys import KeySpec
from ..models.scene_model import Diagnostic

__all__ = ["check_keys", "check_kinds", "is_moment"]

def _kind_example(kind: str) -> str:
    examples = (
        ("number", "write a number, e.g. 0.6"),
        ("integer", "write a whole number, e.g. 64"),
        ("bool", "write true or false"),
        ("string", 'write text in quotes, e.g. "VA-01"'),
        ("rgb", "write [R, G, B] with integers 0..255"),
        ("box", "write [x0, y0, x1, y1] with 4 numbers"),
        ("point", "write [x, y] with 2 numbers"),
        ("moment", 'write seconds, "end", or {"say": "...", "end": true, "plus": 0.2} (end and plus are optional)'),
        ("span", "write [start, end] with 2 moments"),
        ("list", "write a JSON array [...]"),
        ("object", "write a JSON object {...}"),
    )
    for k, msg in examples:
        if k == kind:
            return msg
    return f"write a {kind}"


def _is_num(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _is_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool)


def is_moment(val: Any) -> bool:
    if _is_num(val) or val == "end":
        return True
    if not isinstance(val, dict):
        return False
    if "say" in val:
        return isinstance(val["say"], str) and ("plus" not in val or _is_num(val["plus"])) and ("end" not in val or isinstance(val["end"], bool))
    if "scene" in val and "at" in val:
        return isinstance(val["scene"], str) and is_moment(val["at"])
    return False


def _matches_kind(val: Any, kind: str) -> bool:
    if kind == "any":
        return True
    if kind == "number":
        return _is_num(val)
    if kind == "integer":
        return _is_int(val)
    if kind == "bool":
        return isinstance(val, bool)
    if kind == "string":
        return isinstance(val, str)
    if kind == "rgb":
        return isinstance(val, list) and len(val) == 3 and all(_is_int(v) and 0 <= v <= 255 for v in val)
    if kind == "box":
        return isinstance(val, list) and len(val) == 4 and all(_is_num(v) for v in val)
    if kind == "point":
        return isinstance(val, list) and len(val) == 2 and all(_is_num(v) for v in val)
    if kind == "moment":
        return is_moment(val)
    if kind == "span":
        return isinstance(val, list) and len(val) == 2 and all(is_moment(v) for v in val)
    if kind == "list":
        return isinstance(val, list)
    if kind == "object":
        return isinstance(val, dict)
    return True


def check_keys(data: dict, keys: tuple[KeySpec, ...], file: str, scene: str | None, idx: int | None, diags: list[Diagnostic]) -> None:
    """Record a warning diagnostic for any key in `data` not listed in `keys`.

    >>> d = []; check_keys({"nope": 1}, (KeySpec("ok", "bool", "ok"),), "f.json", None, None, d); len(d)
    1
    """
    allowed = {k.name for k in keys}
    for k in data:
        if k not in allowed:
            matches = difflib.get_close_matches(k, allowed, n=1, cutoff=0.6)
            fix = f"did you mean '{matches[0]}'?" if matches else f"allowed keys: {', '.join(sorted(allowed))}"
            diags.append(Diagnostic("warning", file, scene, idx, k, f"unknown key {k!r}", fix))


def check_kinds(data: dict, keys: tuple[KeySpec, ...], file: str, scene: str | None, idx: int | None, diags: list[Diagnostic]) -> bool:
    """Validate value types in `data` against `keys`; return False if any converted key has an error.

    >>> d = []; check_kinds({"dim": "bad"}, (KeySpec("dim", "number", "d", converted=True),), "f.json", "SC-1", 0, d)
    False
    """
    by_name = {k.name: k for k in keys}
    ok = True
    for k, val in data.items():
        spec = by_name.get(k)
        if spec is None or _matches_kind(val, spec.kind):
            continue
        severity = "error" if spec.converted else "warning"
        if severity == "error":
            ok = False
        fix = _kind_example(spec.kind)
        diags.append(Diagnostic(severity, file, scene, idx, k, f"key {k!r} should be {spec.kind}", fix))
    return ok
