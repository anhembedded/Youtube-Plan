"""The file-safe name of a scene, shared by the split command and the beat previews (D-188)."""
from __future__ import annotations

import re

__all__ = ["safe_scene_name"]


def safe_scene_name(name: object, idx: int = 0) -> str:
    """`name` with every character outside `A-Za-z0-9_-` replaced, or `scene_<idx>` when it is empty.

    >>> safe_scene_name("SC 1"), safe_scene_name("", 3)
    ('SC-1', 'scene_3')
    """
    raw = str(name) if name else f"scene_{idx}"
    return re.sub(r"[^A-Za-z0-9_-]", "-", raw) or f"scene_{idx}"
