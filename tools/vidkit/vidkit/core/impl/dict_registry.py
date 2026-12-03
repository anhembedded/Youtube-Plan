"""A register held in a dict that belongs to the instance."""
from __future__ import annotations

from typing import Callable

from ..contracts.registry import Registry, T
from ..models.errors import VidkitError

__all__ = ["DictRegistry"]


class DictRegistry(Registry[T]):
    """One kind of factory, by name.

    >>> r = DictRegistry()
    >>> r.register("one", lambda: 1, samples=((),))
    >>> (r.names(), r.get("one")(), r.samples("one"))
    (['one'], 1, ((),))
    """

    def __init__(self) -> None:
        self._items: dict[str, tuple[Callable[..., T], tuple[tuple, ...]]] = {}

    def register(self, name: str, factory: Callable[..., T], samples: tuple[tuple, ...] = ()) -> None:
        if not name or not callable(factory):
            raise VidkitError("a registration needs a non-empty name and a callable factory", fix="pass a name and a function that builds the object")
        if name in self._items:
            raise VidkitError(f"{name!r} is already registered", fix="use another name, or remove the second registration")
        self._items[name] = (factory, tuple(samples))

    def get(self, name: str) -> Callable[..., T]:
        if not isinstance(name, str):
            raise VidkitError(f"a registry name must be text, not {type(name).__name__}", fix="pass one of the registered text names")
        if name not in self._items:
            raise VidkitError(f"{name!r} is not registered", fix="use one of: " + ", ".join(self.names()))
        return self._items[name][0]

    def names(self) -> list[str]:
        return sorted(self._items)

    def samples(self, name: str) -> tuple[tuple, ...]:
        self.get(name)
        return self._items[name][1]
