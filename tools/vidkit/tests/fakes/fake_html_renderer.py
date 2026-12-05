"""In-memory fake HtmlRenderer for offline unit and module tests (VK-173, VK-174)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

from vidkit.niche import HtmlRenderer


class FakeHtmlRenderer(HtmlRenderer):
    """Record render requests and write valid placeholder PNG files offline."""

    def __init__(self) -> None:
        self.calls: list[tuple[Path, int, int, str]] = []

    def render_png(self, html: str, out_png: Path, width: int, height: int) -> Path:
        out_png.parent.mkdir(parents=True, exist_ok=True)
        Image.new("RGB", (max(4, width // 20), max(4, height // 20)), (243, 233, 217)).save(out_png)
        self.calls.append((out_png, width, height, html))
        return out_png
