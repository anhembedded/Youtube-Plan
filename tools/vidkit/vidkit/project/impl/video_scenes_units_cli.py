"""The `video-scenes-units` command: write pixel cameras as picture ratios and prove the pixels come back (D-205 3.2, VK-150)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

from vidkit.core import VidkitError

from .camera_units import convert_cameras, picture_size_after_crop
from .console_reporter import ConsoleReporter
from .output_mode import add_json_argument
from .scene_includes import resolve_includes

__all__ = ["add_units_arguments", "run_video_scenes_units", "save_scene_json", "scene_files"]


def scene_files(scene_file: Path, data: dict) -> list[tuple[Path | None, list]]:
    """The scene lists of a project: the `scenes` list itself (path `None`), and the file behind each `include`.

    >>> scene_files(Path("scenes.json"), {"scenes": [{"name": "A"}]})
    [(None, [{'name': 'A'}])]
    """
    out: list[tuple[Path | None, list]] = [(None, [s for s in data.get("scenes", []) if isinstance(s, dict) and "include" not in s])]
    for entry in data.get("scenes", []):
        if isinstance(entry, dict) and isinstance(entry.get("include"), str):
            path = scene_file.parent / entry["include"]
            child = json.loads(path.read_text(encoding="utf-8"))
            out.append((path, child if isinstance(child, list) else [child]))
    return out


def save_scene_json(target: Path, payload: object) -> None:
    """Write JSON to `target`, keeping the old text as `<name>.before-units` (never over an older backup).

    >>> save_scene_json.__name__
    'save_scene_json'
    """
    backup = target.with_name(target.name + ".before-units")
    if not backup.exists():
        backup.write_text(target.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def add_units_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-scenes-units`.

    >>> p = argparse.ArgumentParser(); add_units_arguments(p); p.parse_args(["f"]).check
    False
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--write", action="store_true", help="write ratio cameras (a copy of each changed file is kept as <file>.before-units)")
    parser.add_argument("--check", action="store_true", help="exit 1 while any pixel camera is left")
    add_json_argument(parser)


def _size_lookup(data: dict, images: Path):
    table, tones = data.get("pictures", {}), data.get("picture_tones", {})

    def size_of(va: str):
        if not isinstance(table.get(va), str) or not (images / table[va]).exists():
            return None          # a missing file or a localized (`$lang`) name: the camera stays in pixels
        try:
            with Image.open(images / table[va]) as im:
                size = picture_size_after_crop(im.size, tones.get(va) if isinstance(tones, dict) else None)
        except (OSError, TypeError, ValueError, IndexError):
            return None          # an unreadable picture or an odd `crop`: the camera stays in pixels
        return size if min(size) > 0 else None
    return size_of


def run_video_scenes_units(args: argparse.Namespace, reporter=None) -> int:
    """Report (and with `--write` apply) the conversion of pixel cameras to ratios; ratios are taken after `picture_tones.crop`.

    >>> run_video_scenes_units.__name__
    'run_video_scenes_units'
    """
    reporter = reporter or ConsoleReporter()
    try:
        project = json.loads((args.folder / "project.json").read_text(encoding="utf-8"))
        scene_file = args.folder / project.get("inputs", {}).get("scenes", "scenes.json")
        data = json.loads(scene_file.read_text(encoding="utf-8"))
        resolve_includes(data, scene_file)
        size_of = _size_lookup(data, args.folder / project.get("inputs", {}).get("images", "images"))
        total, left, worst, main_done = 0, [], 0.0, 0
        for path, lst in scene_files(scene_file, data):
            n, kept, err = convert_cameras(lst, size_of)
            total, left, worst = total + n, left + kept, max(worst, err)
            if args.write and n and path is not None:
                shape = json.loads(path.read_text(encoding="utf-8"))
                save_scene_json(path, lst if isinstance(shape, list) else lst[0])
            elif n:
                main_done += n                      # the scenes written in the main file itself were changed in place
        if args.write and main_done:
            save_scene_json(scene_file, data)
        for line in left:
            reporter.info(f"kept pixels: {line}")
        reporter.info(f"cameras converted {total}, kept {len(left)}; largest round-trip error {worst:.2e} px" + ("" if args.write else " (report only; pass --write)"))
        return 1 if args.check and (left or (total and not args.write)) else 0
    except (VidkitError, OSError, json.JSONDecodeError) as e:
        reporter.error(f"ERROR: {e}")
        return 1
