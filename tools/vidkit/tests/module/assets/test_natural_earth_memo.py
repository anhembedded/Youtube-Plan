"""Module tests for the parsed-file memory of `CachedNaturalEarthSource` (VK-72, VK-89, EPIC-052A PF-1)."""
from __future__ import annotations

import json
import os
import pickle
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from vidkit.assets import CachedNaturalEarthSource


def collection(*names):
    return {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"name": n}, "geometry": None} for n in names]}


class TestFeaturesMemory(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.file = Path(self._tmp.name) / "land.geojson"
        self.file.write_text(json.dumps(collection("a")), encoding="utf-8")
        self.source = CachedNaturalEarthSource(cache_dir=self._tmp.name)

    def test_vk89_a_file_that_did_not_change_is_parsed_once(self):
        """VK-89: the second and third call give the same list without reading the JSON again."""
        with mock.patch("vidkit.assets.impl.cached_natural_earth_source.json.loads", wraps=json.loads) as parse:
            first = self.source.features(str(self.file))
            self.assertIs(self.source.features(str(self.file)), first)
            self.assertIs(self.source.features(str(self.file)), first)
        self.assertEqual(parse.call_count, 1)

    def test_vk89_a_file_changed_between_two_reads_gives_the_new_content(self):
        """VK-89: a new size or a new modification time makes the next call read the file again."""
        self.assertEqual([f["properties"]["name"] for f in self.source.features(str(self.file))], ["a"])
        self.file.write_text(json.dumps(collection("a", "b")), encoding="utf-8")
        self.assertEqual([f["properties"]["name"] for f in self.source.features(str(self.file))], ["a", "b"])
        same_size = json.dumps(collection("c", "d"))
        self.file.write_text(same_size, encoding="utf-8")
        later = self.file.stat().st_mtime_ns + 5_000_000_000
        os.utime(self.file, ns=(later, later))
        self.assertEqual([f["properties"]["name"] for f in self.source.features(str(self.file))], ["c", "d"])

    def test_vk89_a_bad_file_is_still_an_error_with_a_fix_and_is_not_remembered(self):
        """VK-89: invalid JSON raises `VidkitError`; after the file is mended the call works."""
        from vidkit.core import VidkitError
        self.file.write_text("{not json", encoding="utf-8")
        with self.assertRaises(VidkitError) as caught:
            self.source.features(str(self.file))
        self.assertTrue(caught.exception.fix)
        self.file.write_text(json.dumps(collection("ok")), encoding="utf-8")
        self.assertEqual(len(self.source.features(str(self.file))), 1)

    def test_vk89_a_pickled_source_leaves_the_parsed_files_behind(self):
        """VK-89: the memory is per process: pickling (as for a worker) drops it, the copy reads for itself."""
        self.source.features(str(self.file))
        copy = pickle.loads(pickle.dumps(self.source))
        self.assertEqual(copy._parsed, {})
        self.assertEqual(len(copy.features(str(self.file))), 1)
        self.assertEqual(len(self.source._parsed), 1)


if __name__ == "__main__":
    unittest.main()
