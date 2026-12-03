"""Small helpers the layer factories share: reading a value, a span, a box or a card line from a scene entry."""
from __future__ import annotations

import functools
from vidkit.core import Rect, Span, VidkitError
from vidkit.fx import CARD_STYLES, CardLine, HighlightMark

from ..models.video_build import SceneScope

__all__ = ["checked_make", "box_of", "card_emphasis", "card_line", "highlight_mark", "lookup", "need", "span_of", "subjects_of", "two_of"]


def need(spec, key: str, scope: SceneScope):
    """The value of `key` in the entry, or a VidkitError that names the scene and the effect."""
    if hasattr(spec, key):
        val = getattr(spec, key)
        if val != "" and val is not None:
            return val
    elif isinstance(spec, dict) and key in spec:
        val = spec[key]
        if val != "" and val is not None:
            return val
    fx_name = getattr(spec, "fx", None) or (spec.get("fx") if isinstance(spec, dict) else "effect")
    raise VidkitError(f"the {fx_name} entry has no `{key}`", scene=scope.name, fix=f"add `{key}` to the entry")


def card_line(item, scope: SceneScope) -> str | CardLine:
    """A line of a card: a plain string, `"---"` (a divider) or `{"text": "...", "style": "title|strong|body|accent|rule"}`; a wrong style is a VidkitError naming the scene."""
    if isinstance(item, str):
        return CardLine("", "rule") if item.strip() == "---" else item
    text = item.get("text", "") if isinstance(item, dict) else getattr(item, "text", "")
    style = item.get("style", "strong") if isinstance(item, dict) else getattr(item, "style", "strong")
    if style not in CARD_STYLES:
        raise VidkitError(f"a card line must be a string or {{\"text\", \"style\"}} with a style of {', '.join(CARD_STYLES)}: {item!r}", scene=scope.name,
                          fix='write the line as "text" or {"text": "...", "style": "title"}')
    opacity = item.get("opacity", 1.0) if isinstance(item, dict) else getattr(item, "opacity", 1.0)
    try:
        return CardLine(str(text), style, float(opacity))
    except (VidkitError, TypeError, ValueError) as exc:
        raise VidkitError(f"a card line opacity must be a number from 0 to 1: {item!r}", scene=scope.name, fix='write {"text": "...", "opacity": 0.4}') from exc


def card_emphasis(item, scope: SceneScope) -> tuple[str, float]:
    """An emphasis of a card: `{"text": "phrase", "at": seconds}` or `{"text": "phrase", "at": {"say": "words"}}`; a missing key is a VidkitError naming the scene."""
    text = item.get("text") if isinstance(item, dict) else None
    if not text or not isinstance(item, dict) or "at" not in item:
        raise VidkitError(f"a card emphasis needs `text` and `at`: {item!r}", scene=scope.name, fix='write {"text": "TWO COMRADES", "at": {"say": "two comrades"}}')
    return str(text), scope.at(item["at"])


def span_of(spec, scope: SceneScope) -> Span:
    """`span` of an entry as scene seconds; the whole scene and the overlap with the next one when it is not given."""
    raw = getattr(spec, "span", None) if not isinstance(spec, dict) else spec.get("span")
    try:
        if raw is None:
            return Span(0.0, scope.seconds + 1.0)
        times = []
        for i, value in enumerate(raw[:2]):
            try:
                times.append(scope.at(value))
            except VidkitError as exc:
                origin = scope.origin
                pointer = (origin[1] + f"/span/{i}" if origin[2] else origin[1]) if origin else None
                raise VidkitError(exc.message, file=exc.file or (origin[0] if origin else None), scene=exc.scene or scope.name,
                                  second=exc.second, fix=exc.fix, pointer=exc.pointer or pointer) from exc
        return Span(*times)
    except VidkitError as exc:
        raise VidkitError(exc.message, file=exc.file, scene=exc.scene or scope.name, second=exc.second, fix=exc.fix, pointer=exc.pointer) from exc


def two_of(spec, scope: SceneScope, key: str) -> tuple:
    """The two values of `key` (the two pictures of FX-06 and FX-16); another count is a VidkitError that names the scene, not a bare ValueError."""
    value = getattr(spec, key, None) if not isinstance(spec, dict) else spec.get(key)
    if value is None:
        value = need(spec, key, scope)
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        fx_name = getattr(spec, "fx", None) or (spec.get("fx") if isinstance(spec, dict) else "effect")
        raise VidkitError(f"the {fx_name} entry needs exactly two `{key}`, got {value!r}", scene=scope.name, fix=f"write two `{key}`, the one above and the one below")
    return tuple(value)


def box_of(spec, scope: SceneScope, key: str = "box") -> tuple[float, float, float, float]:
    box = getattr(spec, key, None) if not isinstance(spec, dict) else spec.get(key)
    if box is None:
        box = need(spec, key, scope)
    if len(box) != 4:
        raise VidkitError(f"`{key}` needs four numbers (x0, y0, x1, y1)", scene=scope.name, fix="write the box in picture pixels")
    return tuple(float(v) for v in box)


def lookup(table, name, what: str, scope: SceneScope):
    """`table[name]` (the cameras or pictures of the scene), or a VidkitError that names the scene and the names that exist."""
    if name not in table:
        raise VidkitError(f"the scene has no {what} named {name!r} (it has: {', '.join(sorted(table)) or 'none'})", scene=scope.name, fix=f"use one of the {what} names of the scene")
    return table[name]


def highlight_mark(entry, scope: SceneScope) -> HighlightMark:
    """An FX-24 mark of an entry: `box`, `start` (seconds or a spoken phrase), optional `until`, `kind`, `grow` and `colour`; its times are scene seconds."""
    g = (lambda k, d=None: entry.get(k, d)) if isinstance(entry, dict) else (lambda k, d=None: getattr(entry, k, d))
    until_raw, col_raw = g("until"), g("colour")
    return HighlightMark(box_of(entry, scope), scope.at(g("start", 0.0)), scope.at(until_raw) if until_raw is not None else None,
                         str(g("kind", "underline")), float(g("grow", 0.35)), tuple(int(v) for v in col_raw) if col_raw is not None else None,
                         tuple(float(v) for v in g("trim")) if g("trim") is not None else None, float(g("write_on", 0.0)), str(g("ease", "smooth")))


def subjects_of(scope: SceneScope, va: str) -> tuple[Rect, ...]:
    """The boxes the scene file declares as the main subject of picture `va`, as rectangles of picture pixels.

    >>> subjects_of.__name__
    'subjects_of'
    """
    return tuple(Rect(*box) for box in scope.subjects.get(va, ()))


def checked_make(make):
    """Decorate a `LayerFactory.make` so a missing or wrong-typed value, or a value-object error with no place, becomes a `VidkitError` naming the scene and the layer with a fix (code rules 10.4).

    >>> checked_make.__name__
    'checked_make'
    """
    @functools.wraps(make)
    def wrapper(self, spec, scope):
        fx = getattr(spec, "fx", None) or (spec.get("fx") if isinstance(spec, dict) else "layer")
        try:
            return make(self, spec, scope)
        except VidkitError as e:
            if e.scene or e.pointer:
                raise
            raise VidkitError(e.message, scene=scope.name, pointer=f"{scope.name}/{fx}", fix=e.fix) from e
        except (KeyError, ValueError, TypeError, IndexError, AttributeError) as e:
            raise VidkitError(f"the {fx} entry has a missing or wrong-typed value ({type(e).__name__}: {e})", scene=scope.name, pointer=f"{scope.name}/{fx}",
                              fix="check the numbers and lists of this entry against `video-describe` for its `fx` (a number where a number is expected, a list of the right length)") from e
    return wrapper
