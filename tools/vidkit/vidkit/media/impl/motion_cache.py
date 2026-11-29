"""Content-addressed cache and LRU cleanup for rendered motion PNG sequences and stills (VK-91)."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import time
from collections.abc import Collection
from pathlib import Path

from vidkit.core import MotionCache, MotionRenderer, validate_bridge_manifest

from ..models.errors import MediaError

__all__ = ["ContentAddressedMotionCache"]

DONE = "done.txt"
LAST_USED = "last_used.txt"
MANIFEST = "bridge-manifest.json"


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def _touch_last_used(folder: Path) -> None:
    tmp = folder / f".{LAST_USED}.{os.getpid()}.tmp"
    try:
        tmp.write_text(str(time.time_ns()), encoding="utf-8")
        os.replace(tmp, folder / LAST_USED)
    except OSError:
        tmp.unlink(missing_ok=True)


def _read_last_used(folder: Path) -> int:
    stamp_file = folder / LAST_USED
    if stamp_file.is_file():
        try:
            raw = stamp_file.read_text(encoding="utf-8").strip()
            if raw:
                return int(raw)
        except (OSError, ValueError):
            pass
    return folder.stat().st_mtime_ns


def _hash_assets(assets_in: dict) -> list[dict]:
    assets_meta = []
    for aid, raw_path in sorted(assets_in.items()):
        p = Path(raw_path)
        if not p.is_file():
            raise MediaError(f"motion asset {aid!r} not found at {p}", file=str(p), fix="verify the asset path referenced by the motion entry")
        assets_meta.append({"id": aid, "path": p.resolve().as_posix(), "sha256": _file_sha256(p)})
    return assets_meta


class ContentAddressedMotionCache(MotionCache):
    """Caches rendered PNG sequences by sha256 of renderer source digest, component version, props, pack tokens, resolution, fps and asset hashes (VK-91).

    >>> ContentAddressedMotionCache(Path("cache"), None).cache_dir.name
    'cache'
    """

    def __init__(self, cache_dir: Path, renderer: MotionRenderer | None, keep_recent_seconds: float = 3600.0) -> None:
        self._cache = Path(cache_dir).resolve()
        self._renderer = renderer
        self._keep_recent = max(0.0, keep_recent_seconds)    # another build on this folder may be drawing from them; the longest measured build took 1737 s (2026-11-29)

    @property
    def cache_dir(self) -> Path:
        return self._cache

    def _enrich_and_hash(self, request: dict) -> tuple[dict, str]:
        if self._renderer is None:
            raise MediaError("no motion renderer configured", fix="pass a MotionRenderer to ContentAddressedMotionCache")
        comp = str(request.get("component", "")).strip()
        if not comp:
            raise MediaError("motion request missing 'component'", fix="specify 'component' in `motions` of scenes.json")
        version = str(request.get("component_version") or self._renderer.component_version(comp))
        assets_meta = _hash_assets(dict(request.get("assets", {})))
        res_hashes = [(k, _file_sha256(Path(v))) for k, v in sorted(dict(request.get("resource_files", {})).items()) if Path(v).is_file()]
        full = {
            "schema_version": 1, "component": comp, "component_version": version,
            "source_digest": self._renderer.source_digest(), "render_settings": self._renderer.render_settings(),
            "width": int(request["width"]), "height": int(request["height"]),
            "fps": float(request["fps"]), "frames": int(request["frames"]),
            "alpha": str(request.get("alpha", "opaque")), "color_space": "srgb_bt709",
            "lang": str(request.get("lang", "en")), "props": request.get("props", {}),
            "theme_pack": request.get("theme_pack", {}), "assets_meta": assets_meta,
        }
        key_payload = {k: v for k, v in full.items() if k != "assets_meta"}
        key_payload["asset_hashes"] = [(a["id"], a["sha256"]) for a in assets_meta] + res_hashes
        digest = hashlib.sha256(json.dumps(key_payload, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
        full["resource_dirs"] = dict(request.get("resource_dirs", {}))
        full["layout_boxes"] = list(request.get("layout_boxes", ()))
        return full, digest

    def _render_into_folder(self, full: dict, digest: str, folder: Path) -> None:
        work = folder.with_name(f"{folder.name}.tmp{os.getpid()}")
        shutil.rmtree(work, ignore_errors=True)
        work.mkdir(parents=True, exist_ok=True)
        try:
            self._renderer.render_sequence(full, work)
            manifest = validate_bridge_manifest(json.loads((work / MANIFEST).read_text(encoding="utf-8")), file=str(work / MANIFEST))
            if manifest["frames"] != full["frames"]:
                raise MediaError(f"renderer wrote {manifest['frames']} frames, expected {full['frames']}", file=str(work), fix="check renderer frame range")
            (work / DONE).write_text(f"{digest}\n", encoding="utf-8")
            _touch_last_used(work)
            if (folder / DONE).is_file():
                shutil.rmtree(work, ignore_errors=True)
            else:
                shutil.rmtree(folder, ignore_errors=True)
                os.replace(work, folder)
        except Exception:
            shutil.rmtree(work, ignore_errors=True)
            raise

    def resolve_sequence(self, request: dict) -> Path:
        full, digest = self._enrich_and_hash(request)
        self._cache.mkdir(parents=True, exist_ok=True)
        folder = self._cache / f"{full['component']}_{digest[:16]}"
        if (folder / DONE).is_file() and (folder / MANIFEST).is_file():
            _touch_last_used(folder)
            return folder
        lock = folder.with_name(f"{folder.name}.lock")
        while True:
            try:
                fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.close(fd)
                break
            except FileExistsError:
                if (folder / DONE).is_file() and (folder / MANIFEST).is_file():
                    return folder
                try:
                    if time.time() - lock.stat().st_mtime > 600:
                        lock.unlink(missing_ok=True)
                except OSError:
                    pass
                time.sleep(0.25)
        try:
            if not ((folder / DONE).is_file() and (folder / MANIFEST).is_file()):
                self._render_into_folder(full, digest, folder)
            _touch_last_used(folder)
        finally:
            lock.unlink(missing_ok=True)
        return folder

    def resolve_still(self, request: dict, frame: int = 0) -> Path:
        full, digest = self._enrich_and_hash(request)
        idx = max(0, min(full["frames"] - 1, int(frame)))
        seq_folder = self._cache / f"{full['component']}_{digest[:16]}"
        if (seq_folder / DONE).is_file() and (seq_folder / f"{idx:06d}.png").is_file():
            return seq_folder / f"{idx:06d}.png"
        still_dir = self._cache / "_stills"
        still_dir.mkdir(parents=True, exist_ok=True)
        out_png = still_dir / f"{full['component']}_{digest[:16]}_{idx:06d}.png"
        if not out_png.is_file():
            self._renderer.render_still(full, out_png, frame=idx)
        return out_png

    def _entries(self) -> list[tuple[int, int, Path]]:
        """`(last used, bytes, folder)` of every finished sequence, newest first."""
        if not self._cache.is_dir():
            return []
        done = [sub for sub in self._cache.iterdir() if sub.is_dir() and (sub / DONE).is_file()]
        found = [(_read_last_used(sub), sum(f.stat().st_size for f in sub.rglob("*") if f.is_file()), sub) for sub in done]
        return sorted(found, key=lambda item: item[0], reverse=True)

    def prune(self, max_entries: int | None = None, max_bytes: int | None = None, pinned: Collection[Path] = ()) -> int:
        keep = {Path(p).resolve() for p in pinned}
        entries = self._entries()
        recent = time.time_ns() - int(self._keep_recent * 1e9)
        keep |= {sub for stamp, _, sub in entries if self._keep_recent and stamp >= recent}
        held = [size for _, size, sub in entries if sub in keep]
        kept_n, kept_b, removed = len(held), sum(held), 0
        for _, size, sub in entries:
            if sub in keep:
                continue
            if (max_entries is not None and kept_n >= max_entries) or (max_bytes is not None and kept_b + size > max_bytes):
                shutil.rmtree(sub, ignore_errors=True)
                removed += 1
            else:
                kept_n, kept_b = kept_n + 1, kept_b + size
        return removed
