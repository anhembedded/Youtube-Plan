"""Module tests for local GeoJSON lookup in CachedNaturalEarthSource (VK-89)."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from vidkit.assets import CachedNaturalEarthSource
from vidkit.core import VidkitError


class TestCachedNaturalEarthLocal(unittest.TestCase):
    """Tests for VK-89."""

    def test_vk_89_features_reads_local_dataset_from_search_dirs_or_file_path(self):
        """VK-89: local GeoJSON files in search_dirs or explicit paths load offline without fetching DEFAULT_URL."""
        sample = {
            "type": "FeatureCollection",
            "features": [{"type": "Feature", "properties": {"name": "Long An"}, "geometry": {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 0]]]}}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cache_dir = tmp_path / "cache"
            local_dir = tmp_path / "local"
            local_dir.mkdir(parents=True)
            ds_path = local_dir / "vn_1963.geojson"
            ds_path.write_text(json.dumps(sample), encoding="utf-8")

            src = CachedNaturalEarthSource(cache_dir=cache_dir, base_url="http://127.0.0.1:9/unused/", search_dirs=(local_dir,))
            self.assertEqual(src.features("vn_1963.geojson")[0]["properties"]["name"], "Long An")
            self.assertEqual(src.features(str(ds_path))[0]["properties"]["name"], "Long An")

    def test_vk_89_features_rejects_traversal_missing_or_invalid_json_with_vidkit_error(self):
        """VK-89: traversal paths, missing local files, and invalid GeoJSON raise VidkitError cleanly."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            bad_file = tmp_path / "bad.geojson"
            bad_file.write_text("{not json", encoding="utf-8")
            src = CachedNaturalEarthSource(cache_dir=tmp_path / "cache", base_url="http://127.0.0.1:9/unused/", search_dirs=(tmp_path,))
            for bad in ("", ".", "../escape.geojson", str(tmp_path / "missing.geojson"), "bad.geojson"):
                with self.assertRaises(VidkitError):
                    src.features(bad)
            self.assertFalse((tmp_path / "escape.geojson").exists())


if __name__ == "__main__":
    unittest.main()
