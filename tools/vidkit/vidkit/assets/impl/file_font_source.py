"""Finds Be Vietnam Pro in the repository, from any working directory (VK-18)."""
from __future__ import annotations

from pathlib import Path

from PIL import ImageFont

from vidkit.core import FontSource

from ..models.errors import FontNotFound

__all__ = ["FileFontSource"]


class FileFontSource(FontSource):
    """Searches `Docs/Resources/Fonts` under every given root; by default under every parent folder of this file.

    >>> FileFontSource("BeVietnamPro").load(20, bold=True).size
    20
    """

    def __init__(self, family: str, roots: list[Path] | None = None) -> None:
        self._family = family
        self._roots = list(roots) if roots is not None else list(Path(__file__).resolve().parents)

    def load(self, size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
        name = f"{self._family}-{'Bold' if bold else 'Regular'}.ttf"
        tried = [root / "Docs" / "Resources" / "Fonts" / name for root in self._roots]
        for path in tried:
            if path.is_file():
                return ImageFont.truetype(str(path), size)
        raise FontNotFound(f"font {name} not found", file=name, fix="searched: " + "; ".join(str(p) for p in tried))
