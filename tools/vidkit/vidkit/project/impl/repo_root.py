"""Find the repository root from a project or video path."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import VidkitError

__all__ = ["find_repo_root"]


def find_repo_root(path: Path) -> Path:
    """Find repository root containing .git above path.

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as d:
    ...     p = Path(d); (p / '.git').mkdir()
    ...     find_repo_root(p) == p
    True
    """
    resolved = path.resolve()
    for parent in [resolved, *resolved.parents]:
        if (parent / ".git").exists():
            return parent
    raise VidkitError("no repository root found above the video folder", file=str(path), fix="pass --repo")
