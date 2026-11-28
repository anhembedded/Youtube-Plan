"""The `video-cutout` command: museum objects cut out of their photographs, with a report and a sheet to check them by eye (VK-93)."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from PIL import Image, ImageOps

from vidkit.assets import (
    ArtifactMatter, CutoutSettings, CutoutSheet, MattingUnavailable, PillowCutoutSheet, PymattingForegroundEstimator, RembgAlphaPredictor, StandardArtifactMatter,
)
from vidkit.core import VidkitError

from ..contracts.commands import CutoutCommand
from ..models.options import CutoutOptions
from .console_reporter import ConsoleReporter

__all__ = ["StandardCutoutCommand", "add_cutout_arguments", "run_video_cutout"]

PICTURES = (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp")
SUFFIX = "-cutout.png"
REPORT = "cutout-report.json"


def _colour(text: str) -> tuple[int, int, int]:
    parts = text.split(",")
    if len(parts) != 3 or not all(p.strip().isdigit() and int(p) <= 255 for p in parts):
        raise argparse.ArgumentTypeError("write a colour as R,G,B with each from 0 to 255")
    return tuple(int(p) for p in parts)


def add_cutout_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-cutout`.

    >>> p = argparse.ArgumentParser(); add_cutout_arguments(p); p.parse_args(["a.jpg", "--out", "o"]).model
    'birefnet-general'
    """
    parser.add_argument("inputs", nargs="+", type=Path, help="photographs, or folders whose pictures are all cut out")
    parser.add_argument("--out", type=Path, required=True, help="the folder for <name>-cutout.png and cutout-report.json")
    parser.add_argument("--model", default=CutoutOptions.model, help="the rembg model (default: %(default)s)")
    parser.add_argument("--erode", type=int, default=0, metavar="PX", help="pull the mask edge in by PX pixels")
    parser.add_argument("--no-defringe", action="store_true", help="keep the edge colours as photographed (no pymatting clean-up)")
    parser.add_argument("--crop-margin", type=int, default=None, metavar="PX", help="crop to the object plus PX pixels (default: keep the frame)")
    parser.add_argument("--contact-sheet", type=Path, default=None, help="the before and after sheet (default: contact-sheet.png in --out)")
    parser.add_argument("--background", type=_colour, default=CutoutOptions.background, help="R,G,B of the dark card on the sheet")
    parser.add_argument("--force", action="store_true", help="replace cut-outs that already exist")


class StandardCutoutCommand(CutoutCommand):
    """Cut every input out; one bad photograph does not stop the others, a missing matting package stops the run at once.

    >>> StandardCutoutCommand.__name__
    'StandardCutoutCommand'
    """

    def __init__(self, matter: ArtifactMatter, sheet: CutoutSheet, reporter) -> None:
        self._matter, self._sheet, self._reporter = matter, sheet, reporter

    @staticmethod
    def _files(inputs: tuple[Path, ...]) -> list[Path]:
        found: list[Path] = []
        for path in map(Path, inputs):
            if path.is_dir():
                found += sorted(p for p in path.iterdir() if p.suffix.lower() in PICTURES and not p.name.endswith(SUFFIX))
            elif path.is_file():
                found.append(path)
            else:
                raise VidkitError("no such photograph or folder", file=str(path), fix="check the path")
        names = [p.stem.lower() for p in found]
        twice = sorted({n for n in names if names.count(n) > 1})
        if not found or twice:
            raise VidkitError(f"two inputs would write the same cut-out: {', '.join(twice)}" if twice else "no picture to cut out",
                              fix=f"give files with different names, of type {', '.join(PICTURES)}")
        return found

    def _one(self, source: Path, target: Path, settings: CutoutSettings) -> tuple[str, ...]:
        with Image.open(source) as opened:
            icc = opened.info.get("icc_profile") if opened.mode in ("RGB", "RGBA") else None
            picture = ImageOps.exif_transpose(opened).convert("RGB")
        cut = self._matter.cut(picture, settings)
        part = target.with_name(f"{target.name}.part")
        cut.image.save(part, format="PNG", icc_profile=icc)
        part.replace(target)
        self._entries[source.name] = {"source": source.as_posix(), "cutout": target.name, **asdict(cut.report)}
        return cut.report.warnings

    def run(self, options: CutoutOptions) -> int:
        """Write the cut-outs, the report and the sheet; 1 when any photograph failed."""
        try:
            files = self._files(options.inputs)
            settings = CutoutSettings(erode_px=options.erode_px, defringe=options.defringe, crop_margin=options.crop_margin)
            options.out.mkdir(parents=True, exist_ok=True)
            rows, failed, self._entries = [], 0, {}
            for source in files:
                target = options.out / f"{source.stem}{SUFFIX}"
                if (target.exists() and not options.force) or target.resolve() == source.resolve():
                    self._reporter.error(f"{target} exists and is kept (use --force to replace it)")
                    failed += 1
                    continue
                try:
                    warnings = self._one(source, target, settings)
                except MattingUnavailable:
                    raise
                except (VidkitError, OSError) as e:
                    self._reporter.error(f"{source.name}: {e}")
                    self._entries[source.name] = {"source": source.as_posix(), "error": str(e)}
                    failed += 1
                    continue
                rows.append((source.name, source, target, warnings))
                self._reporter.info(f"{target.name}: {'; '.join(warnings) if warnings else 'no warning'}")
            self._finish(options, rows)
            return 1 if failed else 0
        except (VidkitError, OSError, ValueError) as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 1

    def _finish(self, options: CutoutOptions, rows: list) -> None:
        report = {"model": options.model, "erode_px": options.erode_px, "defringe": options.defringe, "items": self._entries}
        (options.out / REPORT).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        if rows:
            sheet = self._sheet.write(rows, options.sheet or options.out / "contact-sheet.png", options.background)
            self._reporter.info(f"look at every row before using the cut-outs: {sheet}")


def run_video_cutout(args: argparse.Namespace) -> int:
    """Cut the photographs out and return the exit code.

    >>> run_video_cutout.__name__
    'run_video_cutout'
    """
    options = CutoutOptions(tuple(args.inputs), args.out, args.model, args.erode, not args.no_defringe, args.crop_margin, args.contact_sheet, args.background, args.force)
    reporter = ConsoleReporter()
    matter = StandardArtifactMatter(RembgAlphaPredictor(options.model, reporter), PymattingForegroundEstimator() if options.defringe else None)
    return StandardCutoutCommand(matter, PillowCutoutSheet(), reporter).run(options)
