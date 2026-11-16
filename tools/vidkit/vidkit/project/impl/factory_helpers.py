"""Small helpers the layer factories share: reading a value, a span, a box or a card line from a scene entry."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import CARD_STYLES, CardLine

from ..models.video_build import SceneScope

__all__ = ["box_of", "card_line", "lookup", "need", "span_of", "two_of"]


def need(spec: dict, key: str, scope: SceneScope):
    """The value of `key` in the entry, or a VidkitError that names the scene and the effect."""
    if key not in spec:
        raise VidkitError(f"the {spec.get('fx', 'effect')} entry has no `{key}`", scene=scope.name, fix=f"add `{key}` to the entry")
    return spec[key]


def card_line(item, scope: SceneScope) -> str | CardLine:
    """A line of a card: a plain string, `"---"` (a divider) or `{"text": "...", "style": "title|strong|body|accent|rule"}`; a wrong style is a VidkitError naming the scene."""
    if isinstance(item, str):
        return CardLine("", "rule") if item.strip() == "---" else item
    if not isinstance(item, dict) or item.get("style", "strong") not in CARD_STYLES:
        raise VidkitError(f"a card line must be a string or {{\"text\", \"style\"}} with a style of {', '.join(CARD_STYLES)}: {item!r}", scene=scope.name,
                          fix='write the line as "text" or {"text": "...", "style": "title"}')
    return CardLine(str(item.get("text", "")), item.get("style", "strong"))


def span_of(spec: dict, scope: SceneScope) -> tuple[float, float]:
    """`span` of an entry as scene seconds; the whole scene and the overlap with the next one when it is not given."""
    start, end = spec.get("span", [0, scope.seconds + 1.0])      # by default the effect lasts through the join into the next scene
    return (scope.at(start), scope.at(end))


def two_of(spec: dict, scope: SceneScope, key: str) -> tuple:
    """The two values of `key` (the two pictures of FX-06 and FX-16); another count is a VidkitError that names the scene, not a bare ValueError.

    >>> two_of.__name__
    'two_of'
    """
    value = need(spec, key, scope)
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise VidkitError(f"the {spec.get('fx', 'effect')} entry needs exactly two `{key}`, got {value!r}", scene=scope.name, fix=f"write two `{key}`, the one above and the one below")
    return tuple(value)


def box_of(spec: dict, scope: SceneScope, key: str = "box") -> tuple[float, float, float, float]:
    box = need(spec, key, scope)
    if len(box) != 4:
        raise VidkitError(f"`{key}` needs four numbers (x0, y0, x1, y1)", scene=scope.name, fix="write the box in picture pixels")
    return tuple(float(v) for v in box)


def lookup(table, name, what: str, scope: SceneScope):
    """`table[name]` (the cameras or pictures of the scene), or a VidkitError that names the scene and the names that exist.

    >>> lookup({"main": 1}, "main", "camera", None)
    1
    """
    if name not in table:
        raise VidkitError(f"the scene has no {what} named {name!r} (it has: {', '.join(sorted(table)) or 'none'})", scene=scope.name, fix=f"use one of the {what} names of the scene")
    return table[name]
