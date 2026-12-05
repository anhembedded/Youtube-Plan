"""Chrome headless HTML-to-PNG and Pillow PNG-to-PDF adapters (VK-173, VK-174)."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import tempfile

from PIL import Image

from vidkit.core import VidkitError
from vidkit.niche import HtmlRenderer, PdfBookletWriter

_DEFAULT_BROWSERS = (
    Path("C:/Program Files/Google/Chrome/Application/chrome.exe"),
    Path("C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"),
    Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"),
)


def _find_browser(explicit: Path | None) -> Path:
    if explicit and explicit.exists():
        return explicit
    for candidate in _DEFAULT_BROWSERS:
        if candidate.exists():
            return candidate
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return Path(found)
    raise VidkitError("No headless Chrome/Edge binary found. Fix: pass --chrome-path <path>.")


class ChromeHtmlRenderer(HtmlRenderer):
    """Render an HTML document to a PNG image via headless Chrome/Edge.

    >>> ChromeHtmlRenderer.__name__
    'ChromeHtmlRenderer'
    """

    def __init__(self, chrome_path: Path | None = None) -> None:
        self._chrome_path = chrome_path

    def render_png(self, html: str, out_png: Path, width: int, height: int) -> Path:
        """Render ``html`` to ``out_png`` at ``width x height`` using headless Chrome."""
        browser = _find_browser(self._chrome_path)
        out_png.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tmp:
            tmp.write(html)
            html_path = Path(tmp.name)
        try:
            cmd = [
                str(browser),
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--window-size={width},{height}",
                f"--screenshot={out_png.resolve()}",
                html_path.resolve().as_uri(),
            ]
            proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if proc.returncode != 0 or not out_png.exists():
                raise VidkitError(f"Headless browser render failed for {out_png}: {proc.stderr.strip()}")
            return out_png
        finally:
            html_path.unlink(missing_ok=True)


class PillowPdfBookletWriter(PdfBookletWriter):
    """Merge rendered portrait PNG pages into one multi-page PDF booklet.

    >>> PillowPdfBookletWriter.__name__
    'PillowPdfBookletWriter'
    """

    def write_pdf(self, png_paths: list[Path], out_pdf: Path) -> Path:
        """Save ``png_paths`` into ``out_pdf`` preserving exact page dimensions."""
        if not png_paths:
            raise VidkitError("Cannot write empty PDF booklet: png_paths is empty.")
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        pages = [Image.open(p).convert("RGB") for p in png_paths]
        try:
            pages[0].save(out_pdf, format="PDF", save_all=True, append_images=pages[1:])
        finally:
            for im in pages:
                im.close()
        return out_pdf


__all__ = ["ChromeHtmlRenderer", "PillowPdfBookletWriter"]
