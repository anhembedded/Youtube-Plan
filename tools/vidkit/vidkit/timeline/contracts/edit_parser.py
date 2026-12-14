"""Port: from loaded JSON data to an `EditTimeline` (VK-162)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from ..models import EditTimeline
from .key_catalogue import KeyCatalogue

__all__ = ["EditParser"]


class EditParser(ABC):
    """Reads the data of a `timeline.json`; a wrong key, type or missing key is a `TimelineError` with a `pointer` and a `fix`.

    >>> EditParser.parse.__name__
    'parse'
    """

    @abstractmethod
    def parse(self, data: Mapping, file: str, keys: KeyCatalogue) -> EditTimeline:
        """The timeline in `data`; `file` names it in errors and `keys` checks the keys inside each `layer`."""
