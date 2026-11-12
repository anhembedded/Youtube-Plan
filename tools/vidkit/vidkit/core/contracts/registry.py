"""The abstract register of named factories (VK-14)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Callable, Generic, TypeVar

T = TypeVar("T")

__all__ = ["Registry"]


class Registry(ABC, Generic[T]):
    """Names to factories of one kind. One instance per kind, created by `project` and passed in; there is no global register.

    >>> sorted(Registry.__abstractmethods__)
    ['get', 'names', 'register', 'samples']
    """

    @abstractmethod
    def register(self, name: str, factory: Callable[..., T], samples: tuple[tuple, ...] = ()) -> None:
        """Add a factory; `samples` are argument tuples a contract test uses to build instances. A repeated name is a `VidkitError`."""

    @abstractmethod
    def get(self, name: str) -> Callable[..., T]:
        """The factory (the caller calls it); an unknown name is a `VidkitError` listing the names there are."""

    @abstractmethod
    def names(self) -> list[str]:
        """Registered names, sorted."""

    @abstractmethod
    def samples(self, name: str) -> tuple[tuple, ...]:
        """The sample argument tuples given at registration (empty when none)."""
