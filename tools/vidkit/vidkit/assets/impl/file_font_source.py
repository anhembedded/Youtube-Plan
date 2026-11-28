"""Finds font files for typographic roles in the repository or niche folder (VK-18, VK-68)."""
from __future__ import annotations

from pathlib import Path

from PIL import ImageFont

from vidkit.core import FONT_ROLES, RoleFontSource

from ..models.errors import FontNotFound

__all__ = ["FileFontSource"]


class FileFontSource(RoleFontSource):
    """Searches the `folder` (the repo's `Docs/Resources/Fonts` by default) under every given root or niche folder.

    >>> FileFontSource("BeVietnamPro").load(20, bold=True).size
    20
    """

    def __init__(self, family: str = "BeVietnamPro", roots: list[Path] | None = None,
                 folder: tuple[str, ...] = ("Docs", "Resources", "Fonts"),
                 fonts: dict[str, str] | None = None,
                 niche_dir: Path | None = None) -> None:
        self._family, self._folder = family, folder
        self._roots = list(roots) if roots is not None else list(Path(__file__).resolve().parents)
        self._loaded: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}
        self._fonts = dict(fonts) if fonts is not None else {}
        self._niche_dir = Path(niche_dir) if niche_dir is not None else None

    def _file_for(self, role: str) -> str:
        if role in self._fonts:
            return self._fonts[role]
        if role == "display" and "serif_semibold" in self._fonts:
            return self._fonts["serif_semibold"]
        if role in ("sans_bold", "serif_semibold", "display"):
            return f"{self._family}-Bold.ttf"
        return f"{self._family}-Regular.ttf"

    def load_role(self, role: str, size: int) -> ImageFont.FreeTypeFont:
        key = (role, size)
        if key not in self._loaded:
            self._loaded[key] = self._find(role, size)
        return self._loaded[key]

    def _find(self, role: str, size: int) -> ImageFont.FreeTypeFont:
        if role not in FONT_ROLES:
            raise FontNotFound(f"role '{role}' is not known", file=role, fix=f"use one of: {', '.join(sorted(FONT_ROLES))}")
        name = self._file_for(role)
        tried = []
        if Path(name).is_file():
            return ImageFont.truetype(name, size)
        if self._niche_dir is not None:
            candidate = self._niche_dir / name
            tried.append(candidate)
            if candidate.is_file():
                return ImageFont.truetype(str(candidate), size)
        for root in self._roots:
            candidate = root.joinpath(*self._folder, name)
            tried.append(candidate)
            if candidate.is_file():
                return ImageFont.truetype(str(candidate), size)
            if self._niche_dir is None:
                niche_candidate = root.joinpath("Docs", "Niches", name)
                tried.append(niche_candidate)
                if niche_candidate.is_file():
                    return ImageFont.truetype(str(niche_candidate), size)
        raise FontNotFound(f"font {name} not found", file=name, fix="searched: " + "; ".join(str(p) for p in tried))
