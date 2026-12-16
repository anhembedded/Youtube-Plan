"""Finds the source picture of a plate in the asset register and in its file name (VK-178)."""
from __future__ import annotations

import re
from collections.abc import Mapping

from ..contracts.timeline_lint import OriginResolver

__all__ = ["RegisterOriginResolver"]

_IN_REGISTER = r"\b(VA|VF)-(\d+)"      # patterns as text: `re` caches the compiled form, and a module holds no object made by a call (code rules 2.2)
_IN_NAME = r"(?i)(?<![a-z])(va|vf)-?(\d+)"


class RegisterOriginResolver(OriginResolver):
    """`sources` is the `Source` column of the register by asset id. The row of the plate is read first (the first `VA-nn` or `VF-nn` in it), then its file name (`PL-401_vf11-16x9.mp4` is `VF-11`).

    >>> RegisterOriginResolver({"PL-401": "VF-11 clip"}).resolve("PL-401", None)
    'VF-11'
    >>> RegisterOriginResolver({}).resolve("PL-402", "plates/PL-402_vf05-v.mp4")
    'VF-05'
    """

    def __init__(self, sources: Mapping[str, str]) -> None:
        self._sources = dict(sources)

    def resolve(self, plate: str, file: str | None) -> str | None:
        found = re.search(_IN_REGISTER, self._sources.get(plate, ""))
        if found is None and file:
            found = re.search(_IN_NAME, file.replace("\\", "/").rsplit("/", 1)[-1])
        return f"{found.group(1).upper()}-{int(found.group(2)):02d}" if found else None
