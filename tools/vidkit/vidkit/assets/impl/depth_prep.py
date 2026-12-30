"""One-command hero depth package builder (VK-DEPTH-07)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw

from ..models.matting import CutoutSettings
from .aligned_cutout import aligned_cutout
from .background_fill import fill_background

__all__ = ["prepare_depth_package"]


def _checker(size: tuple[int, int], cell: int = 8) -> Image.Image:
    w, h = size
    tile = Image.new("RGB", size, (196, 196, 196))
    draw = ImageDraw.Draw(tile)
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            if ((x // cell) + (y // cell)) % 2:
                draw.rectangle((x, y, x + cell - 1, y + cell - 1), fill=(128, 128, 128))
    return tile


def _write_sheet(out_dir: Path, stem: str, master: Image.Image, bg: Image.Image,
                 subject: Image.Image, fg: Image.Image | None) -> Path:
    cols = [("master", master, False), ("bg", bg, False), ("subject", subject, False), ("subject", subject, True)]
    if fg is not None:
        cols.extend([("fg", fg, False), ("fg", fg, True)])
    sheet = Image.new("RGB", (160 * len(cols), 100), (30, 30, 30))
    for i, (_, img, use_checker) in enumerate(cols):
        thumb = img.convert("RGBA")
        thumb.thumbnail((160, 90))
        if use_checker:
            canvas = _checker(thumb.size)
            canvas.paste(thumb, (0, 0), thumb)
            sheet.paste(canvas, (i * 160, 5))
        else:
            sheet.paste(thumb, (i * 160, 5), thumb)
    sheet_path = out_dir / f"{stem}-layer-sheet.png"
    sheet.save(sheet_path)
    return sheet_path


def _suggested_stack(stem: str, has_fg: bool) -> list[dict]:
    # D-251 (OPT-B): parallax_px is origin-anchored (0 -> parallax_px at 720p).
    stack = [
        {"picture": f"{stem}-bg", "role": "background", "parallax_px": 5, "blur_px": 2.0, "scale_from": 1.0, "scale_to": 1.015},
        {"picture": f"{stem}-subject", "role": "subject", "parallax_px": 12, "blur_px": 0.0, "scale_from": 1.0, "scale_to": 1.035},
    ]
    if has_fg:
        stack.append({"picture": f"{stem}-fg", "role": "foreground", "parallax_px": 30, "blur_px": 4.0, "scale_from": 1.0, "scale_to": 1.06})
    return stack


def _subject_and_mask(master: Image.Image, mask_path: Path | None, matter, settings):
    if mask_path is not None and matter is not None:
        raise ValueError("pass either mask_path or matter, not both")
    if mask_path is not None:
        mask = Image.open(mask_path).convert("L")
        return aligned_cutout(master, mask).convert("RGBA"), mask, "mask-file", ()
    if matter is None:
        raise ValueError("pass either mask_path or matter")
    cutout = matter.cut(master, settings or CutoutSettings())
    subject = cutout.image.convert("RGBA")
    return subject, subject.getchannel("A"), "auto-matting", cutout.report.warnings


def prepare_depth_package(master_path: Path, mask_path: Path | None, out_dir: Path,
                          fill_method: str = "blur-fill", fg_mask_path: Path | None = None,
                          matter=None, settings=None) -> dict:
    """Emit aligned bg/subject/fg PNGs, mask, dark+checker sheet, report and suggested depth_stack.

    >>> prepare_depth_package.__name__
    'prepare_depth_package'
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = master_path.stem
    master = Image.open(master_path).convert("RGB")
    subject, mask, mask_source, warnings = _subject_and_mask(master, mask_path, matter, settings)
    bg = fill_background(master, mask, fill_method)
    fg = aligned_cutout(master, Image.open(fg_mask_path).convert("L")).convert("RGBA") if fg_mask_path is not None else None
    bg_p, sub_p, mask_p = out_dir / f"{stem}-bg.png", out_dir / f"{stem}-subject.png", out_dir / f"{stem}-mask.png"
    bg.save(bg_p); subject.save(sub_p); mask.save(mask_p)
    files = {"bg": bg_p.name, "subject": sub_p.name, "mask": mask_p.name}
    if fg is not None:
        fg_p = out_dir / f"{stem}-fg.png"
        fg.save(fg_p)
        files["fg"] = fg_p.name
    files["sheet"] = _write_sheet(out_dir, stem, master, bg, subject, fg).name
    alpha_hist = subject.getchannel("A").histogram()
    total = max(1, subject.size[0] * subject.size[1])
    report = {
        "stem": stem, "fill_method": fill_method, "mask_source": mask_source,
        "cutout_warnings": list(warnings), "size": list(master.size),
        "master_sha256": hashlib.sha256(master_path.read_bytes()).hexdigest(),
        "subject_coverage": round((total - alpha_hist[0]) / total, 4),
        "alpha_extrema": list(subject.getchannel("A").getextrema()),
        "files": files, "suggested_depth_stack": _suggested_stack(stem, fg is not None),
    }
    (out_dir / f"{stem}-depth-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report
