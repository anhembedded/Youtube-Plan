"""Past build times kept in a JSON Lines file next to the video (D-191 3.7, VK-112)."""
from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path

from ..contracts.run_history import RunHistory

__all__ = ["JsonlRunHistory"]


class JsonlRunHistory(RunHistory):
    """One JSON object per line in `path` (`<project.output>/run-times.jsonl`); a line that cannot be read (bad JSON, bad UTF-8) is skipped, so a half-written line never stops a build.

    >>> import tempfile
    >>> folder = Path(tempfile.mkdtemp()); h = JsonlRunHistory(folder / "run-times.jsonl")
    >>> h.latest("sample", "libx264", "270x480") is None
    True
    >>> h.append({"quality": "sample", "encoder": "libx264", "size": "270x480", "frames": 30, "workers": 1, "phases": {}})
    >>> h.latest("sample", "libx264", "270x480")["frames"]
    30
    """

    def __init__(self, path: Path) -> None:
        self._path = path

    def latest(self, quality: str, encoder: str, size: str) -> Mapping[str, object] | None:
        if not self._path.is_file():
            return None
        found = None
        for line in self._path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict) and (entry.get("quality"), entry.get("encoder"), entry.get("size")) == (quality, encoder, size):
                found = entry
        return found

    def append(self, entry: Mapping[str, object]) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        with self._path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(dict(entry), ensure_ascii=False) + "\n")
