"""Turns a compiled timeline into the data of a scene file: the tables, the scenes with their sounds, the levels (VK-166, VK-167)."""
from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.timeline import CompiledEdit, EditTimeline

from .sound_ids import is_sound_path

__all__ = ["relative_to", "scene_data"]


def relative_to(base: Path, file: str, written_from: Path) -> str:
    """`file`, written relative to `written_from`, as a path relative to `base` written with `/`.

    >>> relative_to(Path("/p/images"), "../clips/a.mp4", Path("/p/produce"))
    '../clips/a.mp4'
    """
    return os.path.relpath((written_from / file).resolve(), base.resolve()).replace(os.sep, "/")


def scene_index(spans: tuple[tuple[str, float, float], ...], second: float) -> int:
    """The scene that holds `second`; a second past the end belongs to the last scene.

    >>> scene_index((("A", 0.0, 2.0), ("B", 2.0, 5.0)), 2.0)
    1
    """
    return max((k for k, (_, start, _) in enumerate(spans) if start <= second + 1e-9), default=0)


def _sounds(scenes: list[dict], compiled: CompiledEdit, timeline_dir: Path) -> dict[str, list]:
    """Put each effect and bed in the scene it starts in; the levels of the effects come back as the `sound_levels` table."""
    levels: dict[str, list] = {}
    for file, start, seconds, kind, level, fade_in, fade_out, loop in compiled.sounds:
        file = str((timeline_dir / file).resolve()) if is_sound_path(file) else file     # a path is written from the timeline file
        k = scene_index(compiled.spans, start)
        name, s0 = compiled.spans[k][0], compiled.spans[k][1]
        if kind == "sfx":
            if levels.setdefault(file, [level]) != [level]:
                raise VidkitError(f"the effect {file} is used with two levels ({levels[file][0]:g} dB and {level:g} dB)", scene=name,
                                  fix="give every use of the effect the same `gain_db`, or use two different effects")
            scenes[k].setdefault("sfx", []).append({"id": file, "at": round(start - s0, 6), "seconds": seconds, "loop": loop, "fade": [fade_in, fade_out]})
        else:
            j = scene_index(compiled.spans, start + seconds - 1e-6)
            scenes[k].setdefault("music", []).append({"id": file, "below_db": level, "from": round(start - s0, 6), "fade": [fade_in, fade_out],
                                                      "until": {"scene": compiled.spans[j][0], "at": round(start + seconds - compiled.spans[j][1], 6)}})
    return levels


def scene_data(spec: EditTimeline, compiled: CompiledEdit, sizes: Mapping[str, tuple[int, int]], timeline_dir: Path, images: Path) -> dict:
    """The dict a scene file reader takes: `pictures` and `clips` relative to the images folder, tones, subjects in pixels, loudness, the scenes and the effect levels.

    >>> from vidkit.timeline import CompiledEdit as C, EditClip, EditTrack
    >>> t = EditTimeline("timeline/1", (), (), (), None, (EditTrack("v", "video", (EditClip("A", "video", duration=1.0),)),))
    >>> scene_data(t, C(({"name": "SC-A"},), ((),), (("SC-A", 0.0, 1.0),), (), (), (), 1.0, ()), {}, Path("."), Path("."))["scenes"]
    [{'name': 'SC-A'}]
    """
    scenes = [dict(s) for s in compiled.scenes]
    for k in range(1, len(scenes)):
        if scenes[k].get("join") is None:
            # Explicit 0 s join keeps omitted timeline transitions as hard cuts instead of falling back to pack.join (D-251 OPT-B).
            scenes[k]["join"] = {"fx": "FX-11", "seconds": 0.0}
    levels = _sounds(scenes, compiled, timeline_dir)
    data: dict = {"version": 1, "pictures": {p.id: relative_to(images, p.file, timeline_dir) for p in spec.pictures},
                  "clips": {cid: relative_to(images, f, timeline_dir) for cid, f in spec.clips_table}, "scenes": scenes}
    if any(p.tone is not None for p in spec.pictures):
        data["picture_tones"] = {p.id: dict(p.tone) for p in spec.pictures if p.tone is not None}
    subjects = {p.id: [[b[0] * sizes[p.id][0], b[1] * sizes[p.id][1], b[2] * sizes[p.id][0], b[3] * sizes[p.id][1]] for _, b in p.subjects] for p in spec.pictures if p.subjects}
    if subjects:
        data["subjects"] = subjects
    if spec.motions:
        data["motions"] = dict(spec.motions)
    if spec.loudness is not None:
        data["loudness"] = dict(spec.loudness)
    if levels:
        data["sound_levels"] = {k: v for k, v in levels.items()}
    return data
