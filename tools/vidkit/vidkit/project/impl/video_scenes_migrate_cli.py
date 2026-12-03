"""The `video-scenes-migrate` command: rewrite recognisable `layers` scenes as `shots`, keep only proven ones (D-205 3.3, VK-153)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

from vidkit.core import VidkitError

from .console_reporter import ConsoleReporter
from .output_mode import add_json_argument
from .reverse_scene_migrator import ReverseSceneMigrator, _localized
from .fx_names import canonical_fx
from .scene_includes import resolve_includes

_MAP_DEFAULTS = ("style", "look", "fill", "tilt", "label_scale", "border_policy", "subtitle_top", "push", "fig", "land_dataset", "border_dataset")

__all__ = ["add_migrate_arguments", "infer_pack_and_registry", "run_video_scenes_migrate", "save_scene_json", "scene_files"]


def add_migrate_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-scenes-migrate`.

    >>> p = argparse.ArgumentParser(); add_migrate_arguments(p); p.parse_args(["f"]).write
    False
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--write", action="store_true", help="write the proven scenes (a copy of each changed file is kept as <file>.before-migrate); default: only report")
    add_json_argument(parser)


def scene_files(scene_file: Path, data: dict) -> list[tuple[Path | None, list]]:
    """The scene lists to migrate: the `scenes` list itself, and the file behind each `include`."""
    out: list[tuple[Path | None, list]] = [(None, [s for s in data.get("scenes", []) if isinstance(s, dict) and "include" not in s])]
    for entry in data.get("scenes", []):
        if isinstance(entry, dict) and isinstance(entry.get("include"), str):
            path = scene_file.parent / entry["include"]
            child = json.loads(path.read_text(encoding="utf-8"))
            out.append((path, child if isinstance(child, list) else [child]))
    return out


def infer_pack_and_registry(scenes: list[dict], data: dict, picture_dir: Path) -> tuple[dict, dict]:
    """The `pack` and `registry` the video would need: what it already writes, plus one entry per picture size, credit and card seen first.

    >>> infer_pack_and_registry([], {"pack": {"x": 1}}, Path("."))[0]
    {'x': 1}
    """
    pack = json.loads(json.dumps(data.get("pack", {}))) if isinstance(data.get("pack"), dict) else {}
    reg = json.loads(json.dumps(data.get("registry", {}))) if isinstance(data.get("registry"), dict) else {}
    table = data.get("pictures", {}) if isinstance(data.get("pictures"), dict) else {}
    pics = reg.setdefault("pictures", {})
    credits = reg.setdefault("credits", {})
    for sc in scenes:
        for layer in sc.get("layers", []) if isinstance(sc.get("layers"), list) else []:
            if layer.get("picture") in table and layer["picture"] not in pics and (picture_dir / table[layer["picture"]]).exists():
                with Image.open(picture_dir / table[layer["picture"]]) as im:
                    pics[layer["picture"]] = {"size": list(im.size)}
            effect = canonical_fx(layer.get("fx")) if isinstance(layer.get("fx"), str) else None
            if effect == "FX-02" and "backdrop" in layer and not layer.get("transparent") and "picture" not in pack:
                pack["picture"] = {"backdrop": layer["backdrop"]}
            if effect == "FX-08":
                pack.setdefault("map", {k: layer[k] for k in _MAP_DEFAULTS if k in layer})
                reg.setdefault("places", {}).update({p["name"]: [p["lon"], p["lat"]] for p in layer.get("places", []) if isinstance(p, dict) and {"name", "lon", "lat"} <= set(p)})
            if effect == "FX-19" and "credit" not in pack:
                pack["credit"] = {k: layer[k] for k in ("y", "x", "size", "country") if k in layer}
            if effect == "FX-07" and "card" not in pack:
                pack["card"] = {k: layer[k] for k in ("y", "size", "column", "opacity", "panel") if k in layer}
            if effect == "FX-19":
                credits.setdefault(str(layer.get("text", "")), {k: layer.get(k, "") for k in ("category", "badge", "text")})
    return pack, reg


def _migrate_group(migrator: ReverseSceneMigrator, lst: list, pack: dict, registry: dict, reporter) -> tuple[int, int, int, int]:
    """Migrate the scenes of one list in place; `(migrated, kept, keys before, keys after)`."""
    done = kept = before = after = 0
    for i, sc in enumerate(lst):
        new, why = migrator.migrate(sc, pack, registry)
        n = migrator.keys_of(sc)
        before += n
        if new is None:
            kept, after = kept + 1, after + n
            reporter.info(f"kept layers: {sc.get('name')}: {why}")
            continue
        done, after, lst[i] = done + 1, after + migrator.keys_of(new), new
        reporter.info(f"migrated: {sc.get('name')} ({n} -> {migrator.keys_of(new)} keys)")
    return done, kept, before, after


def save_scene_json(target: Path, payload: object, keep_backup: bool = True) -> None:
    """Write JSON to `target`, keeping the old text as `<name>.before-migrate` (never over an older backup)."""
    backup = target.with_name(target.name + ".before-migrate")
    if keep_backup and not backup.exists():
        backup.write_text(target.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def run_video_scenes_migrate(args: argparse.Namespace, reporter=None) -> int:
    """Report (and with `--write` apply) which scenes of a project can be written as `shots` with the same expansion.

    >>> run_video_scenes_migrate.__name__
    'run_video_scenes_migrate'
    """
    reporter = reporter or ConsoleReporter()
    try:
        project = json.loads((args.folder / "project.json").read_text(encoding="utf-8"))
        scene_file = args.folder / project.get("inputs", {}).get("scenes", "scenes.json")
        data = json.loads(scene_file.read_text(encoding="utf-8"))
        resolve_includes(data, scene_file)
        groups = scene_files(scene_file, data)
        if _localized(data) or any(_localized(scenes) for _, scenes in groups):
            raise VidkitError("cannot migrate localized scene data safely", fix="keep the original scenes until migration compares localized inputs")
        if any(isinstance(s, dict) and "template" in s for _, scenes in groups for s in scenes):
            raise VidkitError("cannot migrate alongside template scenes safely", fix="keep the original scenes until migration compares all expanded scenes")
        images = args.folder / project.get("inputs", {}).get("images", "images")
        pack, registry = infer_pack_and_registry([s for _, lst in groups for s in lst], data, images)
        migrator, totals = ReverseSceneMigrator(), [0, 0, 0, 0]
        for path, lst in groups:
            res = _migrate_group(migrator, lst, pack, registry, reporter)
            totals = [a + b for a, b in zip(totals, res)]
            if args.write and res[0] and path is not None:
                shape = json.loads(path.read_text(encoding="utf-8"))
                save_scene_json(path, lst if isinstance(shape, list) else lst[0])
            elif args.write and res[0]:
                items = iter(lst)
                data["scenes"] = [e if not isinstance(e, dict) or "include" in e else next(items) for e in data["scenes"]]
        if args.write and totals[0]:
            data["pack"], data["registry"] = pack, registry      # children read them from the main file
            save_scene_json(scene_file, data)
        done, kept, before, after = totals
        reporter.info(f"scenes migrated {done}, kept as layers {kept}; keys {before} -> {after}" + ("" if args.write else " (report only; pass --write)"))
        return 0
    except (VidkitError, OSError, json.JSONDecodeError) as e:
        reporter.error(f"ERROR: {e}")
        return 1
