"""Module tests for the filesystem fingerprint adapter used by scene cache keys (VK-145)."""
from __future__ import annotations

import os
from pathlib import Path
import tempfile
import unittest

from vidkit.media import LocalFileFingerprintReader
from vidkit.scene import ReflectiveFingerprinter
from PIL import Image
from io import BytesIO


class TestLocalFileFingerprintReader(unittest.TestCase):
    def setUp(self):
        self.reader = LocalFileFingerprintReader()

    def test_geojson_bytes_change_the_scene_key_even_when_size_and_mtime_are_unchanged(self):
        """VK-145, B1: cached map data is fingerprinted by bytes, not its path metadata."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "country.geojson"
            path.write_bytes(b'{"features":[]}')
            before_stat = path.stat()
            fingerprinter = ReflectiveFingerprinter(file_reader=self.reader)
            before = fingerprinter.fingerprint({"dataset": path})
            path.write_bytes(b'{"features":{}}')
            os.utime(path, ns=(before_stat.st_atime_ns, before_stat.st_mtime_ns))
            self.assertEqual(path.stat().st_size, before_stat.st_size)
            self.assertEqual(path.stat().st_mtime_ns, before_stat.st_mtime_ns)
            after = fingerprinter.fingerprint({"dataset": path})
            self.assertNotEqual(before, after)

    def test_clip_directory_names_and_file_metadata_change_the_scene_key(self):
        """VK-145, B2: a user-named PNG sequence directory is not fingerprinted by its folder name alone."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "clip-VA-12"
            root.mkdir()
            frame = root / "00001.png"
            frame.write_bytes(b"frame-a")
            before = self.reader.fingerprint_path(root)
            frame.write_bytes(b"frame-b")
            self.assertNotEqual(before, self.reader.fingerprint_path(root))
            before = self.reader.fingerprint_path(root)
            (root / "00002.png").write_bytes(b"frame-c")
            self.assertNotEqual(before, self.reader.fingerprint_path(root))

    def test_same_size_png_with_restored_mtime_changes_the_clip_directory_key(self):
        """VK-145, B2: image bytes distinguish sequence frames even when name, size and mtime match."""
        def png(rgb):
            stream = BytesIO()
            Image.new("RGB", (1, 1), rgb).save(stream, format="PNG")
            return stream.getvalue()

        with tempfile.TemporaryDirectory() as tmp:
            root, frame = Path(tmp) / "clip", Path(tmp) / "clip" / "00001.png"
            root.mkdir()
            red, green = png((255, 0, 0)), png((0, 255, 0))
            self.assertEqual(len(red), len(green))
            frame.write_bytes(red)
            before_stat = frame.stat()
            before = self.reader.fingerprint_path(root)
            frame.write_bytes(green)
            os.utime(frame, ns=(before_stat.st_atime_ns, before_stat.st_mtime_ns))
            self.assertNotEqual(before, self.reader.fingerprint_path(root))


if __name__ == "__main__":
    unittest.main()
