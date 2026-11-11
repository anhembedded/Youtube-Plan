"""The build manifest, schema 1 (skeleton subset of D-056)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from vidkit.core import MediaFacts

from ..contracts.builders import ManifestWriter
from ..contracts.clock import Clock

__all__ = ["JsonManifestWriter"]


class JsonManifestWriter(ManifestWriter):
    """Writes schema version, time, and the output file's name, size, duration and 12-character SHA-256 of its bytes. Paths use `/`.

    >>> JsonManifestWriter(None).write.__name__
    'write'
    """

    def __init__(self, clock: Clock) -> None:
        self._clock = clock

    def write(self, path: Path, video: Path, facts: MediaFacts) -> Path:
        data = video.read_bytes()
        doc = {"schema": 1, "built_at": self._clock.now_iso(),
               "output": {"file_name": video.name, "size_bytes": len(data), "duration_s": round(facts.duration, 3),
                          "sha256_12": hashlib.sha256(data).hexdigest()[:12]}}
        path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
        return path
