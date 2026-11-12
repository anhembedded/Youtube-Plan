"""Values of an asset register."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["AssetIssue", "AssetRecord"]


@dataclass(frozen=True)
class AssetRecord:
    """One row of an asset register: its ID, the files it names (paths as written), where it came from and its licence; `dropped` rows are kept for the ID.

    >>> AssetRecord("VA-01", ("images/VA-01_a.jpg",), "Met", "Public Domain").dropped
    False
    """
    id: str
    files: tuple[str, ...]
    source: str
    licence: str
    dropped: bool = False


@dataclass(frozen=True)
class AssetIssue:
    """A problem found in a register: which asset, what is wrong and the file concerned, if any.

    >>> AssetIssue("VA-02", "licence is not recorded").file is None
    True
    """
    id: str
    message: str
    file: str | None = None
