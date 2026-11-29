"""The `video-scenes-split` command: split `scenes.json` into one file per scene (D-178, VK-99)."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.commands import SplitCommand
from ..models.options import SplitOptions
from .console_reporter import ConsoleReporter
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root

__all__ = ["StandardSplitCommand", "add_split_arguments", "run_video_scenes_split"]


def add_split_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-scenes-split`.

    >>> p = argparse.ArgumentParser(); add_split_arguments(p); p.parse_args(["f"]).dir
    'scenes'
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--dir", default="scenes", help="subdirectory under the project for child scene files (default: scenes)")
    parser.add_argument("--force", action="store_true", help="overwrite existing child scene files")
    parser.add_argument("--layout", choices=("flat", "folders"), default="flat", help="flat: <dir>/<scene>.json; folders: <dir>/<scene>/scene.json (D-188)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    add_json_argument(parser)


def _safe_name(name: object, idx: int) -> str:
    raw = str(name) if name else f"scene_{idx}"
    cleaned = re.sub(r"[^A-Za-z0-9_-]", "-", raw)
    return cleaned or f"scene_{idx}"


def _relative(dir_name: str, stem: str, layout: str) -> str:
    return f"{dir_name}/{stem}/scene.json" if layout == "folders" else f"{dir_name}/{stem}.json"


def _plan_targets(scenes: list, base_dir: Path, dir_name: str, force: bool, scene_file: Path, layout: str = "flat") -> list[tuple[dict, Path, str]]:
    seen: set[Path] = set()
    plan: list[tuple[dict, Path, str]] = []
    for idx, entry in enumerate(scenes):
        if not isinstance(entry, dict):
            raise VidkitError(f"scene entry {idx} is not an object", file=str(scene_file), fix="ensure every item in `scenes` is a JSON object")
        if "include" in entry:
            raise VidkitError("`scenes.json` already uses `include`", file=str(scene_file), fix="the scene file is already split")
        stem = _safe_name(entry.get("name"), idx)
        rel = _relative(dir_name, stem, layout)
        target = (base_dir / rel).resolve()
        if target in seen:
            raise VidkitError(f"duplicate scene filename {target.name}", file=str(scene_file), fix="give each scene a unique name before splitting")
        if target.exists() and not force:
            raise VidkitError(f"scene file already exists: {target}", file=str(target), fix="pass --force to overwrite existing scene files")
        seen.add(target)
        plan.append((entry, target, rel))
    return plan


class StandardSplitCommand(SplitCommand):
    """Split a project's `scenes.json` into per-scene files without modifying raw scene data (D-178)."""

    def __init__(self, project_loader, reporter) -> None:
        self._project_loader = project_loader
        self._reporter = reporter

    def run(self, options: SplitOptions) -> int:
        """Split `scenes.json` into `<dir>/<scene>.json` and rewrite `scenes.json` with `include` entries."""
        try:
            project = self._project_loader.load(options.folder)
            scene_file = Path(project.scenes or (project.folder / "scenes.json")).resolve()
            if not scene_file.is_relative_to(project.folder.resolve()):
                raise VidkitError(f"scene file {scene_file} belongs to another project", file=str(scene_file), fix=f"split the project that owns {scene_file}")
            raw = json.loads(scene_file.read_text(encoding="utf-8"))
            scenes = raw.get("scenes")
            if not isinstance(scenes, list):
                raise VidkitError("`scenes` must be a list", file=str(scene_file), fix="write `scenes`: [...] in scenes.json")
            plan = _plan_targets(scenes, scene_file.parent, options.dir.strip("/\\"), options.force, scene_file, options.layout)
            for entry, target, _ in plan:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(json.dumps(entry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
                self._reporter.info(f"wrote {target}")
                self._reporter.record_output("project", target)
            raw["scenes"] = [{"include": rel} for _, _, rel in plan]
            scene_file.write_text(json.dumps(raw, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
            self._reporter.info(f"updated {scene_file}")
            self._reporter.record_output("project", scene_file)
            return 0
        except (VidkitError, OSError, json.JSONDecodeError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def run_video_scenes_split(args: argparse.Namespace, reporter=None) -> int:
    """Split `scenes.json` of a project into one file per scene (D-178, VK-99).

    >>> run_video_scenes_split.__name__
    'run_video_scenes_split'
    """
    opts = SplitOptions(folder=args.folder, dir=getattr(args, "dir", "scenes"), force=getattr(args, "force", False), repo=getattr(args, "repo", None), layout=getattr(args, "layout", "flat"))
    repo = opts.repo or find_repo_root(opts.folder)
    return StandardSplitCommand(JsonProjectLoader(repo), reporter or ConsoleReporter()).run(opts)
