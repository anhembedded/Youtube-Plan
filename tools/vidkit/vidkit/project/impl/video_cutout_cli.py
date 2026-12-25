"""The `video-cutout` command: museum objects cut out of their photographs, with a report and a sheet to check them by eye (VK-93)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from dataclasses import asdict
from pathlib import Path

from PIL import Image, ImageOps

from vidkit.assets import (
    ArtifactMatter, CutoutSettings, CutoutSheet, MattingUnavailable, PillowCutoutSheet, PymattingForegroundEstimator, RembgAlphaPredictor, StandardArtifactMatter, aligned_cutout, fill_background,
)
from vidkit.core import VidkitError

from ..contracts.commands import CutoutCommand
from ..models.options import CutoutOptions
from .console_reporter import ConsoleReporter
from .output_mode import add_json_argument

__all__ = ["StandardCutoutCommand", "add_cutout_arguments", "run_video_cutout"]

PICTURES = (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp")
SUFFIX = "-cutout.png"
REPORT = "cutout-report.json"
SHEET = "contact-sheet.png"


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
    parser.add_argument("--contact-sheet", type=Path, default=None, help="the before and after sheet, a .png (default: contact-sheet.png in --out); it covers every cut-out the report lists")
    parser.add_argument("--background", type=_colour, default=CutoutOptions.background, help="R,G,B of the dark card on the sheet")
    parser.add_argument("--force", action="store_true", help="replace cut-outs that already exist")
    parser.add_argument("--manual-mask", type=Path, help="8-bit grayscale mask aligned to one input master")
    parser.add_argument("--background-fill", choices=("blur-fill", "clone-mirror", "opencv-inpaint"), help="fill the masked background region")
    add_json_argument(parser)


class StandardCutoutCommand(CutoutCommand):
    """Cut every input out; one bad photograph does not stop the others, a missing matting package stops the run at once.

    >>> StandardCutoutCommand.__name__
    'StandardCutoutCommand'
    """

    def __init__(self, matter: ArtifactMatter, sheet: CutoutSheet, reporter) -> None:
        self._matter, self._sheet, self._reporter = matter, sheet, reporter

    @staticmethod
    def _files(inputs: tuple[Path, ...], ours: Path | None) -> list[Path]:
        found: list[Path] = []
        for path in map(Path, inputs):
            if path.is_dir():
                found += sorted(p for p in path.iterdir() if p.suffix.lower() in PICTURES and not p.name.endswith(SUFFIX) and p.resolve() != ours)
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

    @staticmethod
    def _stored(path: Path, base: Path) -> str:
        """`path` as the report writes it: relative to the output folder when the two share a drive, so no user folder is recorded."""
        try:
            return Path(os.path.relpath(path.resolve(), base.resolve())).as_posix()
        except ValueError:
            return path.resolve().as_posix()

    @staticmethod
    def _earlier(report: Path) -> dict:
        if not report.is_file():
            return {}
        try:
            data = json.loads(report.read_text(encoding="utf-8"))
            if not isinstance(data.get("items"), dict):
                raise ValueError("no `items` object")
            return data
        except (OSError, ValueError, AttributeError) as e:
            raise VidkitError(f"the earlier report cannot be read and would be lost: {e}", file=str(report), fix="move the file away, or use another --out") from e

    def _guard(self, options: CutoutOptions, files: list[Path], sheet: Path, earlier: dict) -> None:
        """No file this run writes may be one of its photographs or another of its outputs, and a sheet path that holds some other file is not replaced without --force."""
        inputs = {f.resolve() for f in files}
        if options.background_fill and not options.manual_mask:
            raise VidkitError("background fill needs a manual mask", fix="supply --manual-mask")
        if options.manual_mask:
            inputs.add(options.manual_mask.resolve())
            if len(files) != 1 or options.crop_margin is not None or options.erode_px != 0:
                raise VidkitError("manual masking requires one input, no crop margin and no erosion",
                                  fix="give one master image and an aligned mask")
        outputs = [options.out / f"{f.stem}{SUFFIX}" for f in files] + [options.out / REPORT, sheet]
        if options.background_fill:
            outputs += [options.out / f"{f.stem}-bg.png" for f in files]
        clash = next((o for o in outputs if o.resolve() in inputs), None)
        if clash is not None:
            raise VidkitError("an output of this run would replace one of its photographs", file=str(clash), fix="choose another --out or --contact-sheet")
        written = [os.path.normcase(o.resolve()) for o in outputs]
        known = {os.path.normcase((options.out / e["cutout"]).resolve()) for e in earlier.get("items", {}).values() if "cutout" in e}
        if len(set(written)) != len(written) or os.path.normcase(sheet.resolve()) in known:
            raise VidkitError("the contact sheet would replace a cut-out or the report", file=str(sheet), fix="choose another --contact-sheet")
        if sheet.suffix.lower() != ".png":
            raise VidkitError("the contact sheet is a PNG file", file=str(sheet), fix="end --contact-sheet with .png")
        ours = earlier.get("sheet") == self._stored(sheet, options.out)
        if sheet.exists() and not ours and not options.force:
            raise VidkitError("a file that is not a sheet of this folder is already there and is kept", file=str(sheet), fix="choose another --contact-sheet, or use --force")

    @staticmethod
    def _deeper_than_8_bits(source: Path, opened: Image.Image) -> bool:
        """Pillow opens 16-bit colour as 8-bit RGB without a word, so the depth is read from the file: the PNG header, or TIFF tag 258."""
        if opened.format == "PNG":
            with source.open("rb") as file:
                header = file.read(25)
            return len(header) == 25 and header[24] > 8
        if opened.format == "TIFF":
            bits = opened.tag_v2.get(258, 8)
            return max(bits if isinstance(bits, tuple) else (bits,)) > 8
        return False

    def _one(self, source: Path, target: Path, settings: CutoutSettings, manual_mask: Path | None = None, background_fill: str | None = None) -> dict:
        with Image.open(source) as opened:
            if self._deeper_than_8_bits(source, opened):
                raise VidkitError("a picture with more than 8 bits a channel cannot be cut out without changing its pixels", file=str(source),
                                  fix="export it as an 8-bit RGB JPEG, PNG or TIFF (with its colour profile) first")
            grey = opened.mode in ("L", "LA", "1")
            icc = opened.info.get("icc_profile") if opened.mode in ("RGB", "RGBA", "P") or grey else None
            if manual_mask:
                with Image.open(manual_mask) as mask:
                    master = ImageOps.exif_transpose(opened)
                    image = aligned_cutout(master, mask)
                    background = fill_background(master, mask, background_fill) if background_fill else None
                report = {"warnings": [], "method": "manual-mask", "mask": self._stored(manual_mask, target.parent),
                          "mask_sha256": hashlib.sha256(manual_mask.read_bytes()).hexdigest(),
                          "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest()}
            else:
                cut = self._matter.cut(ImageOps.exif_transpose(opened), settings)
                image, report = cut.image, asdict(cut.report)
        part = target.with_name(f"{target.name}.part")
        bg_path = target.with_name(source.stem + "-bg.png") if background_fill else None
        bg_part = bg_path.with_name(bg_path.name + ".part") if bg_path else None
        try:
            (image.convert("LA") if grey else image).save(part, format="PNG", icc_profile=icc)
            if bg_part:
                background.save(bg_part, format="PNG", icc_profile=icc)
            staged = [(part, target)] + ([(bg_part, bg_path)] if bg_part else [])
            self._publish_pair(staged)
        finally:
            part.unlink(missing_ok=True)
            if bg_part:
                bg_part.unlink(missing_ok=True)
        if manual_mask:
            report["cutout_sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
        if background_fill:
            report.update(background=bg_path.name, background_fill=background_fill,
                          background_sha256=hashlib.sha256(bg_path.read_bytes()).hexdigest())
            if background_fill == "blur-fill":
                report["warnings"].append("blur fill can retain the subject silhouette; inspect revealed background")
        return {"source": self._stored(source, target.parent), "cutout": target.name, **report}

    @staticmethod
    def _publish_pair(staged: list[tuple[Path, Path]]) -> None:
        """Restore previous outputs if publishing either staged image fails."""
        backups: dict[Path, Path | None] = {}
        published: list[Path] = []
        try:
            for _, target in staged:
                if target.exists():
                    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temporary:
                        backup = Path(temporary.name)
                    backups[target] = backup
                    shutil.copy2(target, backup)
                else:
                    backups[target] = None
            for part, target in staged:
                part.replace(target)
                published.append(target)
        except Exception:
            for target in reversed(published):
                backup = backups[target]
                if backup is None:
                    target.unlink(missing_ok=True)
                else:
                    backup.replace(target)
            raise
        finally:
            for backup in backups.values():
                if backup is not None:
                    backup.unlink(missing_ok=True)

    def run(self, options: CutoutOptions) -> int:
        """Write the cut-outs, the report and the sheet; 1 when any photograph failed."""
        try:
            sheet = options.sheet or options.out / SHEET
            earlier = self._earlier(options.out / REPORT)
            ours = (options.out / earlier["sheet"]).resolve() if "sheet" in earlier else None      # a sheet an earlier run wrote is not a photograph
            files = self._files(options.inputs, ours)
            self._guard(options, files, sheet, earlier)
            settings = CutoutSettings(erode_px=options.erode_px, defringe=options.defringe, crop_margin=options.crop_margin)
            options.out.mkdir(parents=True, exist_ok=True)
            items, made, failed = dict(earlier.get("items", {})), 0, 0
            try:
                for source in files:
                    done = self._attempt(source, options, settings, items)
                    made, failed = made + done, failed + (not done)
            finally:
                if made or failed:
                    self._finish(options, sheet, items, made)
            return 1 if failed else 0
        except (VidkitError, OSError, ValueError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1

    def _attempt(self, source: Path, options: CutoutOptions, settings: CutoutSettings, items: dict) -> bool:
        target = options.out / f"{source.stem}{SUFFIX}"
        bg_target = options.out / f"{source.stem}-bg.png"
        if options.background_fill and bg_target.exists() and not options.force:
            self._reporter.error(f"{bg_target} exists and is kept (use --force to replace it)")
            return False
        if target.exists() and not options.force:
            msg = f"{target} exists and is kept (use --force to replace it)"
            self._reporter.error(msg)
            self._reporter.record_finding("CUTOUT-SKIPPED", "error", msg, file=str(source))
            return False
        try:
            entry = self._one(source, target, settings, options.manual_mask, options.background_fill)
        except MattingUnavailable:
            raise
        except Exception as e:          # a decoder, Pillow's size guard or memory: report this photograph and go on with the others
            msg = f"{source.name}: {type(e).__name__}: {e}"
            self._reporter.error(msg)
            self._reporter.record_finding("CUTOUT-SKIPPED", "error", msg, file=str(source))
            if source.name not in items or "error" in items[source.name]:
                items[source.name] = {"source": self._stored(source, options.out), "error": str(e)}
            return False
        for other in [name for name, e in items.items() if name != source.name and e.get("cutout") == target.name]:
            del items[other]        # its cut-out has just been replaced, so its row would pair it with another photograph
        settings_used = {"method": "manual-mask"} if options.manual_mask else {"model": options.model, "erode_px": options.erode_px, "defringe": options.defringe}
        items[source.name] = {**entry, "settings": settings_used}
        self._reporter.info(f"{target.name}: {'; '.join(entry['warnings']) if entry['warnings'] else 'no warning'}")
        self._reporter.record_output("cutout", target)
        return True

    def _finish(self, options: CutoutOptions, sheet: Path, items: dict, made: int) -> None:
        """The report first, so a cut-out is never left unrecorded; then the sheet of the rows whose pictures can still be read."""
        rows = [(name, options.out / e["source"], options.out / e["cutout"], tuple(e.get("warnings", ()))) for name, e in sorted(items.items()) if "cutout" in e]
        rows = [row for row in rows if self._readable(row[1]) and self._readable(row[2])]
        draws = bool(rows) and bool(made or sheet.exists())
        report = {"items": items}
        if options.manual_mask:
            report["method"] = "manual-mask"
        else:
            report.update(model=options.model, erode_px=options.erode_px, defringe=options.defringe)
        if draws or sheet.exists():
            report["sheet"] = self._stored(sheet, options.out)
        report_path = options.out / REPORT
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        self._reporter.record_output("report", report_path)
        if draws:
            self._sheet.write(rows, sheet, options.background)
            self._reporter.info(f"look at every row before using the cut-outs: {sheet}")
            self._reporter.record_output("sheet", sheet)

    def _readable(self, path: Path) -> bool:
        if not path.is_file():
            return False
        try:
            with Image.open(path) as picture:
                picture.load()
            return True
        except Exception as e:          # an earlier photograph that went bad must not cost this run its report or its sheet
            msg = f"{path.name} is left off the contact sheet: {type(e).__name__}: {e}"
            self._reporter.error(msg)
            self._reporter.record_finding("CUTOUT-SKIPPED", "error", msg, file=str(path))
            return False


def run_video_cutout(args: argparse.Namespace, reporter=None) -> int:
    """Cut the photographs out and return the exit code.

    >>> run_video_cutout.__name__
    'run_video_cutout'
    """
    options = CutoutOptions(tuple(args.inputs), args.out, args.model, args.erode, not args.no_defringe, args.crop_margin, args.contact_sheet, args.background, args.force, args.manual_mask, args.background_fill)
    active = reporter or ConsoleReporter()
    matter = StandardArtifactMatter(RembgAlphaPredictor(options.model, active), PymattingForegroundEstimator() if options.defringe else None)
    return StandardCutoutCommand(matter, PillowCutoutSheet(), active).run(options)
