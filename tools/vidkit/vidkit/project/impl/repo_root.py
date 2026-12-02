"""Find the repository root from a project or video path."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import Reporter, VidkitError

__all__ = ["find_repo_root", "repo_or_report"]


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


def repo_or_report(repo: Path | None, folder: Path, reporter: Reporter) -> Path | None:
    """`repo`, else the root found above `folder`; when there is none, the error is reported like any other (`ERROR ...` and the JSON `error`) and `None` comes back, so a command exits 1
    without a traceback (TASK-024).

    >>> repo_or_report(Path("r"), Path("."), None) == Path("r")
    True
    """
    if repo is not None:
        return repo
    try:
        return find_repo_root(folder)
    except VidkitError as e:
        reporter.error(f"ERROR: {e}")
        reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), None, None, getattr(e, "fix", None))
        return None
