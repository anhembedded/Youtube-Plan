"""Pillow implementation of StoryboardSheet (D-180, VK-101)."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from PIL import Image, ImageDraw

from ..contracts.storyboard import StoryboardSheet

__all__ = ["PillowStoryboardSheet"]


class PillowStoryboardSheet(StoryboardSheet):
    """Lays out labelled storyboard frames into `storyboard_01.png`... pages with an optional top banner.

    >>> PillowStoryboardSheet().per_page
    24
    """
    LABEL = 20
    BANNER = 32

    def __init__(self, per_page: int = 24, thumb_width: int = 360, columns: int | None = None) -> None:
        if per_page < 1 or thumb_width < 1 or (columns is not None and columns < 1):
            raise ValueError("per_page, thumb_width and columns must be at least 1")
        self.per_page = per_page
        self.thumb_width = thumb_width
        self.columns = columns

    def _columns_for(self, sample: Image.Image) -> int:
        if self.columns is not None:
            return self.columns
        return 6 if sample.height > sample.width else 4

    def _resize(self, path: Path) -> Image.Image:
        with Image.open(path) as img:
            rgb = img.convert("RGB")
            h = max(1, round(rgb.height * (self.thumb_width / rgb.width)))
            return rgb.resize((self.thumb_width, h), Image.Resampling.LANCZOS)

    def _draw_page(self, tiles: Sequence[tuple[Image.Image, str]], cols: int, banner: str | None) -> Image.Image:
        thumb_h = max(img.height for img, _ in tiles)
        rows = (len(tiles) + cols - 1) // cols
        top = self.BANNER if banner is not None else 0
        sheet = Image.new("RGB", (cols * self.thumb_width, top + rows * (thumb_h + self.LABEL)), (24, 24, 24))
        draw = ImageDraw.Draw(sheet)
        if banner is not None:
            draw.rectangle((0, 0, sheet.width, self.BANNER), fill=(150, 32, 32))
            draw.text((8, 8), banner, fill=(255, 255, 255))
        for idx, (img, label) in enumerate(tiles):
            x = (idx % cols) * self.thumb_width
            y = top + (idx // cols) * (thumb_h + self.LABEL)
            sheet.paste(img, (x, y))
            draw.text((x + 4, y + thumb_h + 3), label, fill=(255, 255, 0))
        return sheet

    def make(self, frames: Sequence[tuple[Path, str]], out: Path, banner: str | None) -> tuple[Path, ...]:
        """Write `storyboard_01.png`... to `out` (one tile per frame) and return their paths."""
        if not frames:
            return ()
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        loaded = [(self._resize(Path(p)), label) for p, label in frames]
        cols = self._columns_for(loaded[0][0])
        pages: list[Path] = []
        for start in range(0, len(loaded), self.per_page):
            page = out / f"storyboard_{len(pages) + 1:02d}.png"
            self._draw_page(loaded[start:start + self.per_page], cols, banner).save(page)
            pages.append(page)
        return tuple(pages)
