"""Shared contract test for matting ports (VK-47, VK-93)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageChops

from tests.contracts import check_samples
from tests.fakes.matting import BoxAlphaPredictor, PaintingEstimator
from vidkit.assets import (
    AlphaPredictor,
    ArtifactMatter,
    AssetError,
    CutoutSettings,
    CutoutSheet,
    ForegroundEstimator,
    MattingUnavailable,
    PillowCutoutSheet,
    PymattingForegroundEstimator,
    RembgAlphaPredictor,
    StandardArtifactMatter,
)

ALPHA_SAMPLES = {
    RembgAlphaPredictor: lambda: RembgAlphaPredictor("birefnet-general", None),
}

FOREGROUND_SAMPLES = {
    PymattingForegroundEstimator: lambda: PymattingForegroundEstimator(),
}

MATTER_SAMPLES = {
    StandardArtifactMatter: lambda: StandardArtifactMatter(BoxAlphaPredictor((4, 4, 24, 20)), PaintingEstimator()),
}

SHEET_SAMPLES = {
    PillowCutoutSheet: lambda: PillowCutoutSheet(cell=64),
}


def _gradient_rgb(size: tuple[int, int] = (32, 24)) -> Image.Image:
    w, h = size
    img = Image.new("RGB", size)
    for y in range(h):
        for x in range(w):
            img.putpixel((x, y), ((x * 7) % 256, (y * 11) % 256, ((x + y) * 5) % 256))
    return img


class TestMattingContract(unittest.TestCase):
    def _check_alpha(self, rgb: Image.Image) -> None:
        for cls, predictor in check_samples(self, AlphaPredictor, ALPHA_SAMPLES):
            with self.subTest(cls.__name__):
                try:
                    out = predictor.alpha(rgb)
                except MattingUnavailable:
                    self.skipTest(f"{cls.__name__}: optional package missing")
                self.assertEqual((out.mode, out.size), ("L", rgb.size))

    def _check_foreground(self, rgb: Image.Image, mask: Image.Image) -> None:
        for cls, estimator in check_samples(self, ForegroundEstimator, FOREGROUND_SAMPLES):
            with self.subTest(cls.__name__):
                try:
                    out = estimator.foreground(rgb, mask)
                except MattingUnavailable:
                    self.skipTest(f"{cls.__name__}: optional package missing")
                self.assertEqual((out.mode, out.size), ("RGB", rgb.size))

    def _check_matter(self, rgb: Image.Image) -> None:
        for cls, matter in check_samples(self, ArtifactMatter, MATTER_SAMPLES):
            with self.subTest(cls.__name__):
                settings = CutoutSettings()
                cut = matter.cut(rgb, settings)
                ox, oy, _, _ = cut.report.box
                cw, ch = cut.image.size
                for y in range(ch):
                    for x in range(cw):
                        r, g, b, a = cut.image.getpixel((x, y))
                        if a == 255:
                            sx = x + ox - settings.crop_margin if cut.image.size != rgb.size else x
                            sy = y + oy - settings.crop_margin if cut.image.size != rgb.size else y
                            if 0 <= sx < rgb.width and 0 <= sy < rgb.height:
                                self.assertEqual((r, g, b), rgb.getpixel((sx, sy)))
                with self.assertRaises(AssetError):
                    matter.cut(Image.new("CMYK", (16, 16), (0, 0, 0, 0)), settings)

    def _check_sheet(self, rgb: Image.Image) -> None:
        for cls, sheet in check_samples(self, CutoutSheet, SHEET_SAMPLES):
            with self.subTest(cls.__name__), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                src, cut_path = root / "src.png", root / "cut.png"
                rgb.save(src)
                ImageChops.constant(rgb, 255).convert("RGBA").save(cut_path)
                written = sheet.write([("VA-1", src, cut_path, ())], root / "sheet.png", (20, 22, 26))
                self.assertTrue(written.is_file())
                with Image.open(written) as opened:
                    self.assertGreater(opened.width, 0)

    def test_every_matting_port_satisfies_contract(self) -> None:
        """VK-47, VK-93: every matting port implementation satisfies its output mode, size, opaque-pixel and error contracts."""
        rgb = _gradient_rgb((32, 24))
        mask = BoxAlphaPredictor((4, 4, 24, 20)).alpha(rgb)
        self._check_alpha(rgb)
        self._check_foreground(rgb, mask)
        self._check_matter(rgb)
        self._check_sheet(rgb)
