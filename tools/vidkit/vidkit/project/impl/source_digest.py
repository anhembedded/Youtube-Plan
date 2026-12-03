"""A digest of the vidkit source files, so a changed layer or effect changes every scene-cache key (EPIC-039I, D-205 section 3.1)."""
from __future__ import annotations

import hashlib
from pathlib import Path

__all__ = ["source_digest"]


def source_digest(root: Path) -> str:
    """SHA-256 over the relative path and bytes of every `.py` file under `root`, in sorted order.

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as t:
    ...     _ = (Path(t) / "a.py").write_text("x = 1"); len(source_digest(Path(t)))
    64
    """
    digest = hashlib.sha256()
    for path in sorted(Path(root).rglob("*.py")):
        digest.update(path.relative_to(root).as_posix().encode("utf-8") + b"\0")
        digest.update(path.read_bytes() + b"\0")
    return digest.hexdigest()
