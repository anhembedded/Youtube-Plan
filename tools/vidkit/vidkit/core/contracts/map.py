"""The abstract map data source for vector features (VK-72, D-022)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["MapSource"]


class MapSource(ABC):
    """Provides geographic vector features (GeoJSON-like mapping) for map plates.

    >>> sorted(MapSource.__abstractmethods__)
    ['features']
    """

    @abstractmethod
    def features(self, dataset: str) -> list[dict]:
        """Return GeoJSON feature dicts for dataset (e.g. 'ne_110m_land', 'ne_110m_admin_0_boundary_lines_land')."""
