"""Contract for validating shared Remotion component props (VK-127, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["RemotionPropChecker"]


class RemotionPropChecker(ABC):
    """Validates `motion.props` against `remotion_components.json` before invoking Node.

    >>> RemotionPropChecker.check.__name__
    'check'
    """

    @abstractmethod
    def check(self, component: str, props: dict, registry: dict,
              pointer: str = "", scene: str = "", file: str = "") -> None:
        """Raise `VidkitError` with `pointer` and `fix` if component or props are invalid."""
