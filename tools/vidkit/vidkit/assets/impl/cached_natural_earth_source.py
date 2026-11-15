"""Natural Earth GeoJSON loader with local disk caching (D-022, D-083, VK-72)."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import urllib.request

from vidkit.core import MapSource

__all__ = ["CachedNaturalEarthSource"]

DEFAULT_URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"


class CachedNaturalEarthSource(MapSource):
    """Natural Earth vector feature loader that caches GeoJSON files locally.

    >>> source = CachedNaturalEarthSource()
    >>> isinstance(source, MapSource)
    True
    """

    def __init__(self,
                 cache_dir: Path | str | None = None,
                 base_url: str = DEFAULT_URL,
                 timeout: float = 60.0) -> None:
        if cache_dir is None:
            self._cache_dir = Path(tempfile.gettempdir()) / "vidkit_natural_earth"
        else:
            self._cache_dir = Path(cache_dir)
        self._base_url = base_url.rstrip("/") + "/"
        self._timeout = timeout

    @property
    def cache_dir(self) -> Path:
        return self._cache_dir

    def _fetch_dataset(self, target: Path, dataset: str) -> None:
        self._cache_dir.mkdir(parents=True, exist_ok=True)
        url = self._base_url + dataset
        req = urllib.request.Request(url, headers={"User-Agent": "vidkit-map-engine/1.0"})
        with urllib.request.urlopen(req, timeout=self._timeout) as resp:
            content = resp.read()
        target.write_bytes(content)

    def features(self, dataset: str) -> list[dict]:
        target = self._cache_dir / dataset
        if not target.exists() or target.stat().st_size == 0:
            self._fetch_dataset(target, dataset)
        raw = json.loads(target.read_text(encoding="utf-8"))
        return raw.get("features", [])
