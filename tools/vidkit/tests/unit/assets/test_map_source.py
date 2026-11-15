"""Unit tests for MapSource and CachedNaturalEarthSource (VK-72)."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from vidkit.assets import CachedNaturalEarthSource
from vidkit.core import MapSource


class TestMapSourceUnit(unittest.TestCase):
    def test_vk_72_cached_source_reads_existing_file(self):
        """VK-72: CachedNaturalEarthSource reads from cache directory without network access."""
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp)
            dataset = "ne_50m_land.geojson"
            data = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"name": "Test"}}]}
            (cache / dataset).write_text(json.dumps(data), encoding="utf-8")

            source = CachedNaturalEarthSource(cache_dir=cache)
            self.assertEqual(source.cache_dir, cache)
            feats = source.features(dataset)
            self.assertEqual(len(feats), 1)
            self.assertEqual(feats[0]["properties"]["name"], "Test")
