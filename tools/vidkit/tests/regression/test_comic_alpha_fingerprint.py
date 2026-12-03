import hashlib
from pathlib import Path
import tempfile
import unittest

from PIL import Image

from vidkit.comic import LayerRegion, MasterFrameSpec, PillowLayerDecomposer, PolygonPoint
from vidkit.core import Picture
from vidkit.scene import FileFingerprintReader, ReflectiveFingerprinter


class _StatFileReader(FileFingerprintReader):
    def fingerprint_path(self, path: Path) -> str:
        return hashlib.sha256(path.read_bytes()).hexdigest()


class TestRegressionComicAlphaAndFingerprint(unittest.TestCase):
    def test_regression_comic_master_frame_preserves_alpha_and_fingerprint(self):
        """VK-145, VK-157, EPIC-040B review B-1 (2026-12-03): decomposed cutouts keep clean alpha and Path fields in MasterFrameSpec change fingerprint when file bytes change."""
        with tempfile.TemporaryDirectory() as td:
            img_path = Path(td) / "master.png"
            Image.new("RGBA", (64, 36), (50, 80, 120, 255)).save(img_path)

            region = LayerRegion(
                name="panel",
                polygon=(PolygonPoint(0.2, 0.2), PolygonPoint(0.8, 0.2), PolygonPoint(0.8, 0.8), PolygonPoint(0.2, 0.8)),
                z_order=1,
            )
            spec = MasterFrameSpec(image_path=img_path, regions=(region,))
            fp = ReflectiveFingerprinter(file_reader=_StatFileReader())
            h1 = fp.fingerprint(spec)

            # Mutate image file bytes on disk -> Path content changes fingerprint
            Image.new("RGBA", (64, 36), (220, 100, 40, 255)).save(img_path)
            h2 = fp.fingerprint(spec)
            self.assertNotEqual(h1, h2)

            base = Picture(Image.open(img_path).convert("RGBA"), (0, 0, 0))
            _, fg = PillowLayerDecomposer().decompose(base, spec, {})
            self.assertEqual(fg[0].image.getpixel((0, 0))[3], 0)
            self.assertEqual(fg[0].image.getpixel((32, 18))[3], 255)
