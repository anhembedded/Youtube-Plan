"""Chrome headless HTML-to-PNG and lossless FlateDecode PNG-to-PDF adapters (VK-173, VK-174)."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import tempfile
import zlib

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


def _assemble_pdf(page_specs: list[tuple[int, int, float, float, bytes]]) -> bytes:
    """Assemble a valid multi-page PDF with lossless FlateDecode RGB image streams."""
    objs: list[bytes] = [b"", b"<< /Type /Catalog /Pages 2 0 R >>", b""]
    kids: list[str] = []
    for w_px, h_px, w_pt, h_pt, zdata in page_specs:
        img_id = len(objs)
        cnt_id = img_id + 1
        pag_id = img_id + 2
        kids.append(f"{pag_id} 0 R")
        objs.append(f"<< /Type /XObject /Subtype /Image /Width {w_px} /Height {h_px} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode /Length {len(zdata)} >>\nstream\n".encode("ascii") + zdata + b"\nendstream")
        stream_cmd = f"q\n{w_pt:.2f} 0 0 {h_pt:.2f} 0 0 cm\n/Im0 Do\nQ\n".encode("ascii")
        objs.append(f"<< /Length {len(stream_cmd)} >>\nstream\n".encode("ascii") + stream_cmd + b"endstream")
        objs.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {w_pt:.2f} {h_pt:.2f}] /Resources << /XObject << /Im0 {img_id} 0 R >> >> /Contents {cnt_id} 0 R >>".encode("ascii"))
    objs[2] = f"<< /Type /Pages /Count {len(kids)} /Kids [{' '.join(kids)}] >>".encode("ascii")
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets: list[int] = [0]
    for idx in range(1, len(objs)):
        offsets.append(len(out))
        out.extend(f"{idx} 0 obj\n".encode("ascii") + objs[idx] + b"\nendobj\n")
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objs)}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(f"trailer\n<< /Size {len(objs)} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii"))
    return bytes(out)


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
            if "class='tpl05-fit'" in html:
                check = """<script>document.fonts.ready.then(() => {let p=document.querySelector('.tpl05-fit > div');let t=p.lastElementChild.lastElementChild;function bad(){let b=p.getBoundingClientRect();return b.top<20||b.left<0||b.right>document.body.clientWidth||b.bottom>document.body.clientHeight||p.scrollWidth>p.clientWidth||p.scrollHeight>p.clientHeight}while(bad()&&parseFloat(getComputedStyle(t).fontSize)>36){t.style.fontSize=(parseFloat(getComputedStyle(t).fontSize)-1)+'px'}document.body.dataset.paperOverflow=String(bad())});</script>"""
                html_path.write_text(html.replace('</body>', check + '</body>'), encoding='utf-8')
                check_cmd = [str(browser), '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--virtual-time-budget=1500', f'--window-size={width},{height}', '--dump-dom', html_path.resolve().as_uri()]
                checked = subprocess.run(check_cmd, capture_output=True, text=True, check=False)
                if checked.returncode:
                    raise VidkitError(f"TPL-05 browser layout check failed for {out_png}: {checked.stderr.strip()}")
                if 'data-paper-overflow="true"' in checked.stdout:
                    raise VidkitError(f"TPL-05 text does not fit {width}x{height} with readable type. Fix: shorten or split the dialogue.")
                if 'data-paper-overflow="false"' not in checked.stdout:
                    raise VidkitError(f"TPL-05 layout check did not complete for {out_png}. Fix: inspect the browser and font loading.")
            cmd = [
                str(browser),
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=1",
                "--allow-file-access-from-files",
                "--virtual-time-budget=1500",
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
    """Merge rendered portrait PNG pages into one lossless FlateDecode PDF booklet.

    >>> PillowPdfBookletWriter.__name__
    'PillowPdfBookletWriter'
    """

    def __init__(self, dpi: float = 150.0) -> None:
        self._dpi = dpi

    def write_pdf(self, png_paths: list[Path], out_pdf: Path) -> Path:
        """Write ``png_paths`` into ``out_pdf`` with lossless FlateDecode streams."""
        if not png_paths:
            raise VidkitError("Cannot write empty PDF booklet: png_paths is empty.")
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        specs: list[tuple[int, int, float, float, bytes]] = []
        for p in png_paths:
            with Image.open(p) as im:
                rgb = im.convert("RGB")
                w_px, h_px = rgb.size
                w_pt = w_px * 72.0 / self._dpi
                h_pt = h_px * 72.0 / self._dpi
                specs.append((w_px, h_px, w_pt, h_pt, zlib.compress(rgb.tobytes(), level=6)))
        out_pdf.write_bytes(_assemble_pdf(specs))
        return out_pdf


__all__ = ["ChromeHtmlRenderer", "PillowPdfBookletWriter"]
