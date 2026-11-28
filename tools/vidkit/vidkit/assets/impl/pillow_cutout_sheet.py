"""The before and after sheet of the cut-outs: source, cut-out on a checkerboard, cut-out on a dark card (VK-93)."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

from ..contracts.matting import CutoutSheet

__all__ = ["PillowCutoutSheet"]


class PillowCutoutSheet(CutoutSheet):
    """One row for each cut-out, `cell` pixels square for each of the three pictures, the name and its warnings above the row.

    >>> PillowCutoutSheet(cell=64).cell
    64
    """

    def __init__(self, cell: int = 480, square: int = 16) -> None:
        self.cell, self._square = cell, square

    def _checker(self) -> Image.Image:
        board = Image.new("RGB", (self.cell, self.cell), (255, 255, 255))
        draw = ImageDraw.Draw(board)
        for y in range(0, self.cell, self._square):
            for x in range((y // self._square % 2) * self._square, self.cell, 2 * self._square):
                draw.rectangle((x, y, x + self._square - 1, y + self._square - 1), fill=(180, 180, 180))
        return board

    def _tile(self, path: Path, backdrop: Image.Image) -> Image.Image:
        with Image.open(path) as opened:
            picture = ImageOps.exif_transpose(opened).convert("RGBA")
        picture.thumbnail((self.cell, self.cell), Image.LANCZOS)
        tile = backdrop.convert("RGBA")
        tile.alpha_composite(picture, ((self.cell - picture.width) // 2, (self.cell - picture.height) // 2))
        return tile.convert("RGB")

    def write(self, rows: Sequence[tuple[str, Path, Path, tuple[str, ...]]], out: Path, background: tuple[int, int, int]) -> Path:
        size, head, line = self.cell, 20, 16
        heights = [head + line * len(warnings) + size for _, _, _, warnings in rows]
        sheet = Image.new("RGB", (size * 3, max(1, sum(heights))), (40, 40, 40))
        draw, font, top = ImageDraw.Draw(sheet), ImageFont.load_default(14), 0
        for (name, source, cutout, warnings), height in zip(rows, heights):
            draw.text((6, top + 2), name, font=font, fill=(255, 255, 255))
            for n, text in enumerate(warnings):
                draw.text((6, top + head + n * line), f"warning: {text}", font=font, fill=(255, 190, 80))
            y = top + height - size
            plain = Image.new("RGB", (size, size), (40, 40, 40))
            for column, tile in enumerate((self._tile(source, plain), self._tile(cutout, self._checker()), self._tile(cutout, Image.new("RGB", (size, size), background)))):
                sheet.paste(tile, (column * size, y))
            top += height
        out.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(out)
        return out
