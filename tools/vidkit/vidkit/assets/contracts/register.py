"""The abstract asset register: what a video uses and where it came from (VK-20)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..models.register import AssetIssue, AssetRecord

__all__ = ["AssetRegister"]


class AssetRegister(ABC):
    """Reads the register of a script and checks it against the files.

    >>> sorted(AssetRegister.__abstractmethods__)
    ['check', 'read']
    """

    @abstractmethod
    def read(self, script: Path) -> list[AssetRecord]:
        """The rows of the register in `script`, in order; `AssetError` when there is no register or a row cannot be read."""

    @abstractmethod
    def check(self, records: list[AssetRecord], root: Path) -> list[AssetIssue]:
        """Problems found: a row with no file whose name starts with its ID (other files named in the row are references and not checked), a file with the
        ID that does not exist under `root`, a missing source or licence; a row made in the project (a licence on the `no_file_licences` list) needs no file. A dropped row is never a problem."""
