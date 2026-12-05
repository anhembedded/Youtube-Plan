"""Helpers the timeline build shares with the scene builder: fades, the text of motions, scene origins as relative paths (EPIC-016D, EPIC-041G)."""
from __future__ import annotations

import dataclasses
from pathlib import Path

from ..models.scene_model import SceneFileSpec
from .project_scene_builder import fade_of

__all__ = ["fade_of", "motion_texts", "relative_origins"]


def motion_texts(motions: dict) -> tuple[tuple[str, str], ...]:
    """`(VA id, text)` for every string in the `props` of the `motions`, each once; the missing-character lint reads them because a motion layer has no text of its own.

    >>> motion_texts({"VA-9": {"component": "HistoricalMap", "props": {"stops": [{"name": "Hà Nội"}], "title": "Map"}}})
    (('VA-9', 'Hà Nội'), ('VA-9', 'Map'))
    """
    out: list[tuple[str, str]] = []

    def walk(va: str, node: object) -> None:
        if isinstance(node, str):
            out.append((va, node))
        elif isinstance(node, dict):
            for value in node.values():
                walk(va, value)
        elif isinstance(node, (list, tuple)):
            for value in node:
                walk(va, value)
    for va, entry in motions.items():
        if isinstance(entry, dict):
            walk(va, entry.get("props", {}))
    return tuple(dict.fromkeys(out))


def relative_origins(spec: SceneFileSpec, folder: Path) -> SceneFileSpec:
    """The scene file with each scene's file written from the project folder with `/`; a file outside the folder keeps its absolute path (written with `/`).

    >>> relative_origins(SceneFileSpec(), Path(".")).scenes
    ()
    """
    base = Path(folder).resolve()

    def rel(origin):
        if origin is None:
            return None
        file = Path(origin[0])
        return (file.relative_to(base).as_posix() if file.is_relative_to(base) else file.as_posix(), origin[1], origin[2])
    return dataclasses.replace(spec, scenes=tuple(dataclasses.replace(s, origin=rel(s.origin)) for s in spec.scenes))
