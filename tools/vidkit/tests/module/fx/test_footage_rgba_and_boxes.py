"""Module tests for RGBA PNG-sequence compositing in FootageLayer and QA layout_boxes vs FX-14 subtitles (VK-91)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from tests.fakes.doubles import make_ctx
from vidkit.core import Composition, CvCubicSampler, PaddedLanczosSampler, PillowCanvas, Rect
from vidkit.fx import Dateline, FootageLayer, SourceLineLayer, SubtitleLayer
from vidkit.media import SequenceFootageClip
from vidkit.qa import MapContentRule, TextOverlapRule
from vidkit.scene import LayeredScene


class TestFootageLayerRgbaCompositing(unittest.TestCase):
    def _make_rgba_clip(self, folder: Path, size: tuple[int, int] = (80, 45)) -> SequenceFootageClip:
        folder.mkdir(parents=True, exist_ok=True)
        w, h = size
        files = []
        for idx in range(6):
            im = Image.new("RGBA", size, (0, 0, 0, 0))
            draw = ImageDraw.Draw(im)
            draw.rectangle((round(w * 0.25), round(h * 0.22), round(w * 0.50), round(h * 0.78)), fill=(220, 180, 60, 255))
            draw.rectangle((round(w * 0.56), round(h * 0.22), round(w * 0.81), round(h * 0.78)), fill=(220, 180, 60, 128))
            p = folder / f"{idx:06d}.png"
            im.save(p)
            files.append(p)
        boxes = ({"id": "legend", "role": "legend", "box": [0.68, 0.65, 0.96, 0.92]},)
        return SequenceFootageClip(files, size, 10.0, rgba=True, layout_boxes=boxes)

    def test_transparent_footage_preserves_alpha_when_scaled_and_on_1_to_1_fast_path(self) -> None:
        """VK-91: FootageLayer(transparent=True) composites straight RGBA on both scaled Affine warp and 1:1 exact copy paths."""
        with tempfile.TemporaryDirectory() as tmp:
            base_rgb = (24, 52, 112)
            for size in ((80, 45), (160, 90)):
                clip = self._make_rgba_clip(Path(tmp) / f"rgba_{size[0]}", size=size)
                for sampler in (PaddedLanczosSampler(), CvCubicSampler()):
                    with self.subTest(size=size, sampler=type(sampler).__name__):
                        canvas = PillowCanvas((160, 90), base_rgb)
                        fl = FootageLayer(clip, sampler, "", (0.0, 0.5), fit="contain", transparent=True)
                        self.assertEqual(fl.kind, "overlay")
                        fl.draw(canvas, 0.1, make_ctx())
                        out = canvas.image.convert("RGB")
                        self.assertEqual(out.getpixel((5, 5)), base_rgb)
                        self.assertEqual(out.getpixel((60, 45)), (220, 180, 60))
                        mid = out.getpixel((110, 45))
                        self.assertTrue(110 <= mid[0] <= 135 and 105 <= mid[1] <= 125 and 80 <= mid[2] <= 95, f"unexpected alpha blend: {mid}")

    def test_default_opaque_footage_keeps_existing_black_backdrop_behavior(self) -> None:
        """VK-91: transparent=False remains 100% backward-compatible with existing FX-17 opaque flattening."""
        with tempfile.TemporaryDirectory() as tmp:
            clip = self._make_rgba_clip(Path(tmp) / "rgba")
            canvas = PillowCanvas((160, 90), (24, 52, 112))
            fl = FootageLayer(clip, PaddedLanczosSampler(), "NARA", (0.0, 0.5), fit="contain", transparent=False)
            fl.draw(canvas, 0.1, make_ctx())
            self.assertEqual(canvas.image.convert("RGB").getpixel((5, 5)), (0, 0, 0))


class TestFootageLayoutBoxesInQa(unittest.TestCase):
    def test_text_overlap_rule_catches_fx14_subtitles_band_and_dateline_against_layout_boxes(self) -> None:
        """VK-91: TextOverlapRule checks exported FX-17 layout_boxes against FX-20, FX-14 subtitles and subtitle band."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "000000.png"
            Image.new("RGBA", (160, 90), (240, 230, 210, 255)).save(p)
            boxes = (
                {"id": "title_cartouche", "role": "title", "box": [0.04, 0.04, 0.48, 0.24]},
                {"id": "legend_box", "role": "legend", "box": [0.35, 0.72, 0.65, 0.92]},
            )
            clip = SequenceFootageClip([p] * 50, (160, 90), 10.0, rgba=True, layout_boxes=boxes)
            fl = FootageLayer(clip, PaddedLanczosSampler(), "Natural Earth PD", (0.0, 5.0))
            ctx = make_ctx()
            clash_scene = LayeredScene(
                "SC-2",
                Composition(1920, 1080, 10, 5.0),
                (
                    fl,
                    Dateline("CHANG'AN · 752 CE", (0.0, 5.0), y=0.10, x=0.20, align="left"),
                    SubtitleLayer([(0.0, 5.0, "uncertain Asian routes")], (0.0, 5.0), size=48, bottom=0.88),
                ),
            )
            findings = TextOverlapRule(ctx, band=Rect(600, 820, 1300, 980)).check(clash_scene)
            msgs = "\n".join(f.message for f in findings)
            self.assertIn("title_cartouche", msgs)
            self.assertIn("legend_box", msgs)
            self.assertIn("subtitle band", msgs)

            clean_clip = SequenceFootageClip([p] * 50, (160, 90), 10.0, rgba=True, layout_boxes=({"id": "title_cartouche", "role": "title", "box": [0.05, 0.05, 0.40, 0.21]},))
            clean_scene = LayeredScene(
                "SC-2",
                Composition(1920, 1080, 10, 5.0),
                (
                    FootageLayer(clean_clip, PaddedLanczosSampler(), "Natural Earth PD", (0.0, 5.0)),
                    SourceLineLayer("Natural Earth PD", (0.0, 5.0), base_size=14, y=0.95),
                    SubtitleLayer([(0.0, 5.0, "uncertain Asian routes")], (0.0, 5.0), size=20, bottom=0.89),
                ),
            )
            self.assertEqual(TextOverlapRule(ctx).check(clean_scene), [])
            self.assertEqual(MapContentRule().check(clean_scene), [])


if __name__ == "__main__":
    unittest.main()
