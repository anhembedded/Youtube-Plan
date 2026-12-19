"""Natural Earth GeoJSON loader with local disk caching (D-022, D-083, VK-72, VK-89)."""
from __future__ import annotations

from collections.abc import Sequence
import json
from pathlib import Path
import tempfile
import urllib.request

from vidkit.core import MapSource, VidkitError

__all__ = ["CachedNaturalEarthSource"]

DEFAULT_URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"


class CachedNaturalEarthSource(MapSource):
    """Natural Earth and local GeoJSON vector feature loader with local disk caching.

    >>> source = CachedNaturalEarthSource()
    >>> isinstance(source, MapSource)
    True
    """

    def __init__(self,
                 cache_dir: Path | str | None = None,
                 base_url: str = DEFAULT_URL,
                 timeout: float = 60.0,
                 search_dirs: Sequence[Path | str] = ()) -> None:
        self._cache_dir = Path(tempfile.gettempdir()) / "vidkit_natural_earth" if cache_dir is None else Path(cache_dir)
        self._base_url = base_url.rstrip("/") + "/"
        self._timeout = timeout
        self._search_dirs = tuple(Path(d) for d in search_dirs)
        self._parsed: dict[str, tuple[tuple, list[dict]]] = {}        # path -> (mtime_ns, size), the features read from it (EPIC-052A)

    def __getstate__(self) -> dict:
        """The parsed files stay in the process that read them: a worker reads its own, so a pickled source is small."""
        return {**self.__dict__, "_parsed": {}}

    @property
    def cache_dir(self) -> Path:
        return self._cache_dir

    def _safe_under(self, base: Path, dataset: str) -> Path | None:
        base_res = base.resolve()
        candidate = (base_res / dataset).resolve()
        return candidate if candidate.is_relative_to(base_res) else None

    def _local_path(self, dataset: str) -> Path | None:
        direct = Path(dataset)
        if direct.is_absolute() and direct.is_file():
            return direct
        for folder in self._search_dirs:
            candidate = self._safe_under(folder, dataset)
            if candidate is not None and candidate.is_file():
                return candidate
        return direct if ("/" in dataset or "\\" in dataset) and direct.is_file() else None

    def fingerprint_paths(self, dataset: str) -> tuple[Path, ...]:
        """Return the candidates `features` may read without scanning unrelated project output folders."""
        name = str(dataset).strip()
        direct = Path(name)
        paths: list[Path | None] = [direct]
        paths.extend(self._safe_under(folder, name) for folder in self._search_dirs)
        if not direct.is_absolute() and "/" not in name and "\\" not in name:
            paths.extend((self._cache_dir / name, self._safe_under(self._cache_dir, name)))
        return tuple(dict.fromkeys(Path(path) for path in paths if path is not None))

    def _fetch_dataset(self, target: Path, dataset: str) -> None:
        self._cache_dir.mkdir(parents=True, exist_ok=True)
        url = self._base_url + dataset
        req = urllib.request.Request(url, headers={"User-Agent": "vidkit-map-engine/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=self._timeout) as resp:
                content = resp.read()
        except Exception as exc:
            raise VidkitError(f"cannot load map dataset {dataset!r}: {exc}", fix="place the .geojson file in the project folder or check the dataset name") from exc
        target.write_bytes(content)

    def features(self, dataset: str) -> list[dict]:
        name = str(dataset).strip()
        if not name or name in {".", ".."}:
            raise VidkitError(f"invalid map dataset name {dataset!r}", fix="give a .geojson filename")
        local = self._local_path(name)
        if local is None:
            target = self._safe_under(self._cache_dir, name)
            if target is None or Path(name).is_absolute() or "/" in name or "\\" in name:
                raise VidkitError(f"map dataset {dataset!r} not found", fix="place the .geojson file in search_dirs or give an existing file path")
            if not target.exists() or target.stat().st_size == 0:
                self._fetch_dataset(target, name)
        else:
            target = local
        return self._read(target)

    def _read(self, target: Path) -> list[dict]:
        """The features of `target`, read again only when its time or size changed; the list is shared, callers must not change it."""
        try:
            stat = target.stat()
            version = (stat.st_mtime_ns, stat.st_size)
            held = self._parsed.get(str(target))
            if held is not None and held[0] == version:
                return held[1]
            raw = json.loads(target.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise VidkitError(f"cannot read GeoJSON dataset {target}: {exc}", fix="check that the file is valid UTF-8 GeoJSON") from exc
        if not isinstance(raw, dict) or not isinstance(raw.get("features"), list):
            raise VidkitError(f"invalid GeoJSON FeatureCollection in {target}", fix="expected top-level {'type': 'FeatureCollection', 'features': [...]}")
        self._parsed[str(target)] = (version, raw["features"])
        return raw["features"]
