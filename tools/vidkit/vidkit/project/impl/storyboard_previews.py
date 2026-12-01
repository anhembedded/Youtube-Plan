"""Which scenes a storyboard draws and the `preview.png` of each beat folder (D-188, VK-102)."""
from __future__ import annotations

import json
from collections.abc import Sequence
from pathlib import Path

from vidkit.core import Ctx, VidkitError

from ..models.video_build import BuiltVideo
from ..models.video_project import VideoProject
from .scene_includes import resolve_includes
from .scene_names import safe_scene_name

__all__ = ["chosen_spans", "preview_targets", "write_previews"]


def chosen_spans(spans: Sequence, only: Sequence[str]) -> list:
    """The spans named by `only`, in video order; every span when `only` is empty. An unknown name is an error.

    >>> chosen_spans([], ())
    []
    """
    if not only:
        return list(spans)
    known = [s.name for s in spans]
    missing = [name for name in only if name not in known]
    if missing:
        raise VidkitError(f"no scene named {', '.join(missing)}", fix=f"use one of: {', '.join(known)}")
    return [s for s in spans if s.name in only]


def _read_scene_file(scene_file: Path) -> dict:
    try:
        return json.loads(scene_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise VidkitError(f"the scene file is not valid JSON: {e.msg} at line {e.lineno}", file=str(scene_file), fix="fix the JSON syntax") from e


def _beat_folder_problem(name: str, origin: Path, root: Path, seen: set[Path]) -> str | None:
    folder = origin.parent
    if origin.name != "scene.json" or folder.parent.resolve() != (root / "scenes").resolve():
        return "is not `scenes/<scene>/scene.json`"
    if origin in seen:
        return "holds more than one scene"
    return None if folder.name == safe_scene_name(name) else f"sits in the folder {folder.name!r}, not {safe_scene_name(name)!r}"


def preview_targets(project: VideoProject) -> dict[str, Path]:
    """`scene name -> preview.png` path for a project split with `--layout folders`; refuses any other layout.

    >>> preview_targets.__name__
    'preview_targets'
    """
    scene_file = Path(project.scenes or (project.folder / "scenes.json")).resolve()
    merged, origins, _ = resolve_includes(_read_scene_file(scene_file), scene_file)
    out: dict[str, Path] = {}
    seen: set[Path] = set()
    for scene, origin in zip(merged.get("scenes", []), origins):
        name = str(scene.get("name"))
        problem = _beat_folder_problem(name, origin, scene_file.parent, seen)
        if problem:
            raise VidkitError(f"--previews needs one folder per scene: {name} {problem}", file=str(origin),
                              fix="on a whole scenes.json run `video-scenes-split --layout folders`; on a flat split move each file to `scenes/<scene>/scene.json` and update its `include`")
        seen.add(origin)
        out[name] = origin.parent / "preview.png"
    return out


def _middle_frame(video, k: int) -> int:
    slot = video.slots[k]
    lead = video.joins[k - 1].frames if k else 0
    pure = slot.frames - lead
    return slot.start + (lead + pure // 2 if pure > 0 else slot.frames // 2)


def write_previews(built: BuiltVideo, ctx: Ctx, targets: dict[str, Path], names: Sequence[str]) -> list[Path]:
    """Draw the middle frame of the pure range of each named scene into its `preview.png`; returns the files written (none when `targets` is empty).

    >>> write_previews(None, None, {}, [])
    []
    """
    if not targets:
        return []
    video, fps = built.scene, built.scene.composition.fps
    written = []
    for k, name in enumerate(video.scene_names):
        if name in names and name in targets:
            video.frame(_middle_frame(video, k) / fps, ctx).convert("RGB").save(targets[name])
            written.append(targets[name])
    return written
