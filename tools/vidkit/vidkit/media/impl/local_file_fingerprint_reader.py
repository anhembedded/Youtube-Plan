"""Filesystem snapshots used by the scene cache (VK-145, B1, B2)."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path

from vidkit.scene import FileFingerprintReader

__all__ = ["LocalFileFingerprintReader"]

_PRUNED_DIRS = (".git", "node_modules")


class LocalFileFingerprintReader(FileFingerprintReader):
    """Snapshots files, GeoJSON bytes and directory entries for scene-cache keys.

    >>> LocalFileFingerprintReader.__name__
    'LocalFileFingerprintReader'
    """

    def __init__(self) -> None:
        self._file_cache: dict[Path, tuple[int, int, int, int, str]] = {}

    def fingerprint_path(self, path: Path) -> str:
        """Hash file bytes and directory entries; missing paths remain stable until they appear."""
        path = Path(path)
        if path.is_file():
            return self._file_token(path, path.name)
        if path.is_dir():
            return self._directory_token(path)
        return f"missing|{path.as_posix()}"

    def _file_token(self, path: Path, name: str) -> str:
        stat = path.stat()
        cached = self._file_cache.get(path)
        identity = (stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns, getattr(stat, "st_ino", 0))
        # On Windows st_ctime is creation time. Rewritten bytes can have the
        # same size and restored mtime without changing that value or the inode.
        if os.name == "nt" or cached is None or cached[:4] != identity:
            content = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    content.update(chunk)
            self._file_cache[path] = (*identity, content.hexdigest())
        return hashlib.sha256(f"{name}|{identity}|{self._file_cache[path][4]}".encode()).hexdigest()

    def _directory_token(self, root: Path) -> str:
        digest = hashlib.sha256()
        for folder, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = sorted(d for d in dirs if d not in _PRUNED_DIRS)
            base = Path(folder)
            for name in sorted(files):
                path = base / name
                if path.is_symlink():
                    raise OSError(f"symbolic link in input directory: {path}")
                relative = path.relative_to(root).as_posix()
                digest.update(relative.encode())
                digest.update(self._file_token(path, relative).encode())
            for name in dirs:
                path = base / name
                if path.is_symlink():
                    raise OSError(f"symbolic link in input directory: {path}")
                digest.update(f"dir|{path.relative_to(root).as_posix()}".encode())
        return digest.hexdigest()
