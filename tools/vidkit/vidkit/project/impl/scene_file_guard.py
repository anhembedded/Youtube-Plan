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


def localize(data, lang: str, file: str, where: str = "$"):
    """The scene data for one language: an object `{"$lang": {"en": ..., "vi": ...}}` anywhere in it is replaced by the value of `lang`; a language that is not
    there is a `VidkitError` naming the file (the two languages of a video share one timeline and differ only in such values, VK-38).

    >>> localize({"lines": {"$lang": {"en": ["Hi"], "vi": ["Chào"]}}}, "vi", "s.json")
    {'lines': ['Chào']}
    """
    if isinstance(data, dict):
        if "$lang" in data:
            options = data["$lang"]
            if set(data) != {"$lang"} or not isinstance(options, dict):
                raise VidkitError(f"a `$lang` object at {where} must be alone and hold one value for each language", file=file, fix='write {"$lang": {"en": ..., "vi": ...}} with no other key')
            if lang not in options or options[lang] is None:
                raise VidkitError(f"the text at {where} has no `{lang}` version", file=file, fix=f"add `{lang}` to the `$lang` object (it has: {', '.join(options)})")
            return localize(options[lang], lang, file, f"{where}.$lang.{lang}")
        return {key: localize(value, lang, file, f"{where}.{key}") for key, value in data.items()}
    if isinstance(data, list):
        return [localize(value, lang, file, f"{where}[{k}]") for k, value in enumerate(data)]
    return data
