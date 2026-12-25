"""Draws contact sheets of a video."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from PIL import Image, ImageDraw

from ..contracts.review import FrameGrabber, SheetMaker
from ..models.review import Sheets

__all__ = ["GridSheetMaker"]


class GridSheetMaker(SheetMaker):
    """Tiles of `tile` pixels wide in `columns` columns and `per_sheet` tiles to a page, each under a label of its second in yellow on dark grey, pages named
    `sheet_01.png`, `sheet_02.png` ... The defaults are the owner's choice for a 1080-pixel-wide video (2026-11-11): a quarter of the frame, enough to read a line of
    text. A frame that cannot be taken is left out of the sheet and its second is not on any page.

    >>> GridSheetMaker(None).per_sheet
    12
    """
    LABEL = 18

    def __init__(self, grabber: FrameGrabber, tile: int = 270, columns: int = 4, per_sheet: int = 12, reporter=None) -> None:
        if tile < 1 or columns < 1 or per_sheet < 1:
            raise ValueError("a sheet needs a tile width, a column count and a page size of at least 1")
        self._grabber, self.tile_width, self.columns, self.per_sheet, self._reporter = grabber, tile, columns, per_sheet, reporter

    def make(self, path: Path, times: Sequence[float], out: Path) -> Sheets:
        """Grab and write frames ``per_sheet`` valid tiles at a time so RAM stays bounded."""
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        pages, skipped, buffer = [], [], []
        def flush() -> None:
            page_idx = len(pages) + 1
            page = out / f"sheet_{page_idx:02d}.png"
            self._page(buffer).save(page)
            pages.append(page)
            buffer.clear()
            if self._reporter:
                self._reporter.info(f"contact sheet {page_idx} saved: {page.name}")
        for k in range(0, len(times), self.per_sheet):
            chunk = times[k:k + self.per_sheet]
            for t, image in zip(chunk, self._grabber.grab_many(path, chunk, self.tile_width)):
                if image is None:
                    skipped.append(t)
                    continue
                buffer.append((f"{t:.1f}s", image))
                if len(buffer) >= self.per_sheet:
                    flush()
        if buffer:
            flush()
        return Sheets(tuple(pages), tuple(skipped))

    def tile(self, frames: Sequence[tuple[str, Image.Image]], out: Path) -> Sheets:
        """Page the labelled frames `per_sheet` to a page; nothing is skipped here.

        >>> import tempfile; d = tempfile.mkdtemp(); len(GridSheetMaker(None, tile=4).tile([("a", Image.new("RGB", (4, 4)))], Path(d)).pages)
        1
        """
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        total_pages = (len(frames) + self.per_sheet - 1) // self.per_sheet if frames else 0
        pages = []
        for k in range(0, len(frames), self.per_sheet):
            page_idx = k // self.per_sheet + 1
            page = out / f"sheet_{page_idx:02d}.png"
            self._page(frames[k:k + self.per_sheet]).save(page)
            pages.append(page)
            if self._reporter:
                self._reporter.info(f"contact sheet {page_idx}/{total_pages} saved: {page.name}")
        return Sheets(tuple(pages), ())

    def _page(self, part: Sequence[tuple[str, Image.Image]]) -> Image.Image:
        height = max(image.height for _, image in part)
        rows = (len(part) + self.columns - 1) // self.columns
        sheet = Image.new("RGB", (self.columns * self.tile_width, rows * (height + self.LABEL)), (24, 24, 24))
        draw = ImageDraw.Draw(sheet)
        for j, (label, image) in enumerate(part):
            x, y = (j % self.columns) * self.tile_width, (j // self.columns) * (height + self.LABEL)
            sheet.paste(image.convert("RGB"), (x, y + self.LABEL))
            draw.text((x + 4, y + 3), label, fill=(255, 255, 0))
        return sheet
