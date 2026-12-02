"""Which seconds `video-frame` draws: a stretch by step or count, whole scenes, or the join between two scenes (D-191 3.1, VK-106)."""
from __future__ import annotations

from collections.abc import Sequence

from vidkit.core import VidkitError
from vidkit.scene import Scene

__all__ = ["check_selection", "join_seconds", "label_for", "range_seconds", "scene_at", "scene_seconds"]

CUT_HALF_WINDOW = 0.5  # seconds either side of a hard cut that `--join` shows (D-191 3.1)
DEFAULT_JOIN_FRAMES = 6
DEFAULT_SCENE_FRAMES = 3


def _even(first: float, last: float, n: int) -> list[float]:
    """`n` seconds evenly from `first` to `last` inclusive (just `first` when `n` is 1).

    >>> _even(0.0, 1.0, 3)
    [0.0, 0.5, 1.0]
    """
    if n == 1:
        return [first]
    return [first + (last - first) * i / (n - 1) for i in range(n)]


def check_selection(at: Sequence[float], start: float | None, end: float | None, scenes: Sequence[str], join: str | None, every: float | None, count: int | None) -> None:
    """Refuse a flag the chosen way of picking seconds would ignore: one of `--at`, `--from/--to`, `--scene`, `--join`; `--to` only with `--from`; `--every` only with `--from`;
    `--count` not with `--at` (the D-2 finding of EPIC-034: these were dropped without a word; TASK-024).

    >>> check_selection((), 0.0, 4.0, (), None, 1.0, None)
    >>> check_selection((), None, None, ("SC-1",), None, 2.0, None)
    Traceback (most recent call last):
    ...
    vidkit.core.models.errors.VidkitError: --every only goes with --from/--to - fix: use --count N to choose how many frames of a scene or join
    """
    ways = [name for name, used in (("--at", bool(at)), ("--from", start is not None), ("--scene", bool(scenes)), ("--join", join is not None)) if used]
    if len(ways) > 1:
        raise VidkitError(f"{' and '.join(ways)} pick seconds in different ways", fix="keep one of them")
    if end is not None and start is None:
        raise VidkitError("--to only goes with --from", fix="add --from SECOND, or drop --to")
    if every is not None and start is None:
        raise VidkitError("--every only goes with --from/--to", fix="use --count N to choose how many frames of a scene or join")
    if count is not None and at:
        raise VidkitError("--count does not go with --at", fix="list the seconds after --at, or use --from/--to with --count")


def range_seconds(start: float, end: float, every: float | None, count: int | None) -> list[float]:
    """The seconds of `[start, end)` at a step of `every`, or `count` of them evenly.

    >>> range_seconds(0, 2, 0.5, None)
    [0.0, 0.5, 1.0, 1.5]
    >>> range_seconds(0, 2, None, 4)
    [0.0, 0.5, 1.0, 1.5]
    """
    if end <= start:
        raise VidkitError(f"--to {end:g} is not after --from {start:g}", fix="give --to larger than --from")
    if (every is None) == (count is None):
        raise VidkitError("--from/--to needs exactly one of --every and --count", fix="add --every SECONDS (a step) or --count N (how many frames)")
    if every is not None:
        if every <= 0:
            raise VidkitError(f"--every {every:g} is not a step", fix="give --every larger than 0")
        n = int((end - start) / every - 1e-9) + 1
        return [start + i * every for i in range(n)]
    if count < 1:
        raise VidkitError(f"--count {count} is not a number of frames", fix="give --count of at least 1")
    return [start + (end - start) * i / count for i in range(count)]


def _frames(count: int | None, default: int) -> int:
    """How many frames to draw: `count`, or the default when it is not given; under 1 is an error.

    >>> _frames(None, 3), _frames(5, 3)
    (3, 5)
    """
    if count is None:
        return default
    if count < 1:
        raise VidkitError(f"--count {count} is not a number of frames", fix="give --count of at least 1")
    return count


def _slot_of(scene: Scene, name: str) -> tuple[int, str]:
    names = getattr(scene, "scene_names", None)
    if not names:
        raise VidkitError("this video is not a sequence of named scenes", fix="use --at or --from/--to instead")
    for k, n in enumerate(names):
        if n.upper() == name.upper():
            return k, n
    raise VidkitError(f"the video has no scene {name}", fix=f"use one of {', '.join(names)}")


def scene_seconds(scene: Scene, names: Sequence[str], count: int | None, fps: float, seconds: float) -> list[float]:
    """The frames of each scene asked for: `count` evenly from its start to its last frame, or three (start, middle, last) by default.

    >>> from types import SimpleNamespace as NS
    >>> sc = NS(scene_names=("A", "B"), slots=(NS(start=0, frames=10), NS(start=10, frames=20)))
    >>> scene_seconds(sc, ["B"], None, 10, 3.0)
    [1.0, 1.95, 2.9]
    """
    out: list[float] = []
    for name in names:
        k, _ = _slot_of(scene, name)
        slot = scene.slots[k]
        first, last = slot.start / fps, min((slot.start + slot.frames - 1) / fps, seconds - 1 / fps)
        out.extend(dict.fromkeys(_even(first, max(first, last), _frames(count, DEFAULT_SCENE_FRAMES))))
    return out


def join_seconds(scene: Scene, name: str, count: int | None, fps: float, seconds: float) -> list[float]:
    """The frames across the join of scene `name` and the one after it: evenly over the overlap of a transition, or over half a second either side of a hard cut.

    >>> from types import SimpleNamespace as NS
    >>> sc = NS(scene_names=("A", "B"), slots=(NS(start=0, frames=10), NS(start=10, frames=20)), joins=(NS(frames=4),))
    >>> join_seconds(sc, "A", 2, 10, 3.0)
    [1.0, 1.2]
    """
    k, n = _slot_of(scene, name)
    if k + 1 >= len(scene.slots):
        raise VidkitError(f"{n} is the last scene, there is no join after it", fix=f"name a scene before the last, e.g. {scene.scene_names[-2] if len(scene.scene_names) > 1 else 'a longer video'}")
    n_frames = _frames(count, DEFAULT_JOIN_FRAMES)
    boundary = scene.slots[k + 1].start / fps
    overlap = scene.joins[k].frames
    if overlap > 0:
        return [boundary + (overlap / fps) * i / n_frames for i in range(n_frames)]
    last = seconds - 1 / fps
    seen: list[float] = []
    for i in range(n_frames):
        t = min(max(boundary - CUT_HALF_WINDOW + 2 * CUT_HALF_WINDOW * i / n_frames, 0.0), last)
        if t not in seen:
            seen.append(t)
    return seen


def scene_at(scene: Scene, t: float, fps: float) -> str | None:
    """The scene whose frame shows at second `t` (the one `Scene.frame` picks), or `None` for a video that is not a sequence.

    >>> from types import SimpleNamespace as NS
    >>> sc = NS(scene_names=("A", "B"), slots=(NS(start=0, frames=10), NS(start=10, frames=20)))
    >>> scene_at(sc, 1.2, 10)
    'B'
    """
    names, slots = getattr(scene, "scene_names", None), getattr(scene, "slots", None)
    if not names or not slots:
        return None
    i = round(t * fps)
    return names[max(k for k, s in enumerate(slots) if s.start <= max(i, 0))]


def label_for(t: float, scene_name: str | None, precision: int) -> str:
    """The label of a sheet tile: the second and the scene.

    >>> label_for(12.5, "SC-3", 1)
    '12.5s SC-3'
    """
    return f"{t:.{precision}f}s" + (f" {scene_name}" if scene_name else "")
