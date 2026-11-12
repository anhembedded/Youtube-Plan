"""Turns the raw errors of a bad scene file into errors that name the file and the scene."""
from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from vidkit.core import VidkitError

__all__ = ["guarded", "localize"]


@contextmanager
def guarded(file: str, scene: str | None = None) -> Iterator[None]:
    """Inside the block a missing key, a wrong type or a value out of range becomes a `VidkitError` that names `file` and `scene`; a `VidkitError` gets the file and scene when it has none.

    >>> try:
    ...     with guarded("scenes.json", "SC-1"):
    ...         {}["pictures"]
    ... except VidkitError as e:
    ...     e.scene
    'SC-1'
    """
    try:
        yield
    except VidkitError as e:
        if e.file is not None and (e.scene is not None or scene is None):
            raise
        raise VidkitError(e.message, file=e.file or file, scene=e.scene or scene, second=e.second, fix=e.fix) from e
    except KeyError as e:
        raise VidkitError(f"the scene file refers to or needs {e.args[0]!r}, which is not there", file=file, scene=scene,
                          fix="check the names of the pictures, cameras, scenes and sounds, and that every required key is written") from e
    except (ValueError, TypeError, IndexError) as e:
        raise VidkitError(f"a value in the scene file is not usable: {e}", file=file, scene=scene, fix="check the numbers and lists written for this scene") from e


def localize(data, lang: str, file: str):
    """The scene data for one language: an object `{"$lang": {"en": ..., "vi": ...}}` anywhere in it is replaced by the value of `lang`; a language that is not
    there is a `VidkitError` naming the file (the two languages of a video share one timeline and differ only in such values, VK-38).

    >>> localize({"lines": {"$lang": {"en": ["Hi"], "vi": ["Chào"]}}}, "vi", "s.json")
    {'lines': ['Chào']}
    """
    if isinstance(data, dict):
        if set(data) == {"$lang"}:
            if lang not in data["$lang"]:
                raise VidkitError(f"a text of the scene file has no `{lang}` version", file=file, fix=f"add `{lang}` to the `$lang` object (it has: {', '.join(data['$lang'])})")
            return localize(data["$lang"][lang], lang, file)
        return {key: localize(value, lang, file) for key, value in data.items()}
    if isinstance(data, list):
        return [localize(value, lang, file) for value in data]
    return data
