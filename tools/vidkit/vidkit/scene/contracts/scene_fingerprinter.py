"""The abstract fingerprint of a built scene (VK-145, D-205)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["SceneFingerprinter"]


class SceneFingerprinter(ABC):
    """Turns an object that decides what a scene draws into a short text that is equal exactly when the drawn frames are equal.

    >>> sorted(SceneFingerprinter.__abstractmethods__)
    ['fingerprint']
    """

    @abstractmethod
    def fingerprint(self, subject: object) -> str:
        """A hexadecimal digest of `subject`, equal across runs and processes for equal content; `SceneError` (naming the place and the fix) when a part of it cannot be fingerprinted."""
