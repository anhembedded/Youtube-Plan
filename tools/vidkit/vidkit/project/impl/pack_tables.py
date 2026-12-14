"""The tables of the niche pack that a compiled timeline may name, handed to the scene reader as its `pack` (VK-177)."""
from __future__ import annotations

__all__ = ["as_json", "with_pack_tables"]


def as_json(value):
    """A fresh copy of a pack table with its tuples as lists, the shape a layer written in JSON has (a layer that takes a value from a table may then be changed without touching the pack).

    >>> as_json({"a": ((1, 2),)})
    {'a': [[1, 2]]}
    """
    if isinstance(value, dict):
        return {k: as_json(v) for k, v in value.items()}
    return [as_json(v) for v in value] if isinstance(value, (list, tuple)) else value


def with_pack_tables(data: dict, tables: dict) -> dict:
    """`data` with `pack` holding `tables` (`particle_presets`, `looks`, `easings`, `defaults`) beside what the data already had there; `data` itself is not changed.

    >>> with_pack_tables({"scenes": []}, {"looks": {"warm": {"tint": (1, 2, 3)}}})["pack"]
    {'looks': {'warm': {'tint': [1, 2, 3]}}}
    """
    return {**data, "pack": {**data.get("pack", {}), **as_json(tables)}} if tables else data
