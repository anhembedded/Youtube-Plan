"""The abstract builder of an encoder command line."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import PurePath

from vidkit.core import Composition

from ..models.profile import EncodeProfile

__all__ = ["CommandBuilder"]


class CommandBuilder(ABC):
    """Builds the argument list of one encoder run; pure, so it is tested without running a tool (VK-34).

    >>> sorted(CommandBuilder.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, executable: str, composition: Composition, audio: PurePath | None, out: PurePath, profile: EncodeProfile) -> list[str]:
        """The full command: `executable` first, raw RGB24 frames on stdin, `out` last. Paths are written with `/` on every system."""
