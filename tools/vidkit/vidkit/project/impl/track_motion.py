"""A layer that follows a tracked region of a clip: the path comes from a `track.json` made by `video-track` (VK-135, D-199 section 3.8)."""
from __future__ import annotations

import bisect
import json
from pathlib import Path

from vidkit.core import Span, VidkitError
from vidkit.scene import LayerMotion

__all__ = ["TrackMotion", "track_motion"]


class TrackMotion(LayerMotion):
    """Moves a layer by how far the tracked region has moved since second `origin` of the clip, scaled from clip pixels to frame pixels; after the path ends it holds its last place.

    >>> from vidkit.core import Span
    >>> TrackMotion("car", ((0.0, 10.0, 5.0), (1.0, 20.0, 5.0)), (0.0, 0.0), 2.0, 0.0).sample(0.5, Span(0, 2))[:2]
    (10.0, 0.0)
    """

    def __init__(self, name: str, samples: tuple[tuple[float, float, float], ...], lost: tuple[float, ...], scale: float, origin: float) -> None:
        self._name, self._s, self._lost, self._scale, self._origin = name, samples, tuple(lost), scale, origin
        self._times = [s[0] for s in samples]
        self._base = self._at(origin)

    def _at(self, ct: float) -> tuple[float, float]:
        """Position of the region at clip second `ct`, linear between samples and held outside them."""
        i = bisect.bisect_right(self._times, ct)
        if i <= 0:
            return self._s[0][1:]
        if i >= len(self._s):
            return self._s[-1][1:]
        a, b = self._s[i - 1], self._s[i]
        u = (ct - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0.0
        return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u

    @property
    def lost_at_second(self) -> float | None:
        """The clip second the path is lost from, or `None` when it never is."""
        return min(self._lost) if self._lost else None

    @property
    def origin(self) -> float:
        """The clip second that is layer second 0."""
        return self._origin

    def is_lost(self, ct: float) -> bool:
        """True when the path ended or the region could not be followed at clip second `ct`."""
        return bool(self._lost) and ct >= min(self._lost) - 1e-9

    def sample(self, t: float, span: Span) -> tuple[float, float, float, float, float]:
        x, y = self._at(self._origin + t)
        return ((x - self._base[0]) * self._scale, (y - self._base[1]) * self._scale, 1.0, 1.0, 0.0)

    def detail_at(self, t: float) -> str:
        """What `--info` shows: the path name and whether it is lost at `t`."""
        return f"track {self._name}" + (" LOST" if self.is_lost(self._origin + t) else "")


def _number(value: object, what: str, pointer: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise VidkitError(f"`track.{what}` {value!r} is not a number", pointer=pointer, fix=f"write `{what}` as a number of seconds")
    return float(value)


def track_motion(cfg: object, scope, pointer: str) -> TrackMotion:
    """Make the motion of a `track` object `{"file": "track.json", "name": "car", "from": 0.0}`; the file is relative to the project folder."""
    if not isinstance(cfg, dict) or "file" not in cfg or "name" not in cfg:
        raise VidkitError(f"`track` {cfg!r} needs `file` and `name`", pointer=pointer, fix='write "track": {"file": "track.json", "name": "car"}')
    path = (scope.folder or Path(".")) / str(cfg["file"])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        entry = data["tracks"][str(cfg["name"])]
        size = entry.get("size", data.get("size"))               # per track; the old file-wide `size` is the fallback
        samples = tuple((float(s[0]), float(s[1]), float(s[2])) for s in entry["samples"])
        if not samples or float(size[0]) <= 0:
            raise ValueError("no samples or a width of 0")
    except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
        raise VidkitError(f"cannot read track {cfg['name']!r} from {path.name}: {e!r}", pointer=pointer, file=str(path), fix="make it with `vidkit video-track <clip> --box x0 y0 x1 y1 --name <name> --out <file>`") from e
    origin = _number(cfg.get("from", samples[0][0]), "from", pointer)
    return TrackMotion(str(cfg["name"]), samples, tuple(float(v) for v in entry.get("lost", ())), scope.size[0] / float(size[0]), origin)
