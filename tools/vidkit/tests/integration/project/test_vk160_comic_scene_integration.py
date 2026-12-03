from pathlib import Path
import unittest

from PIL import Image

from vidkit.assets import FileCharacterBundleSource
from vidkit.comic import (
    DeadpanHoldLayer,
    ExtractedBubbleOverlayLayer,
    MasterFrameMotionLayer,
    SpeechBubbleSpec,
)
from vidkit.core import Composition, Picture, PillowCanvas, Span
from vidkit.qa import RuleLinter, SplitAttentionRule
from vidkit.scene import LayeredScene
from tests.fakes.doubles import make_ctx


class TestVk160ComicSceneIntegration(unittest.TestCase):
    def test_vk160_comic_scene_make_and_describe(self):
        """VK-160, VK-161: builds a 2s comic scene from AMN-15 gemma/cap bundles, renders frames and passes SplitAttentionRule."""
        char_root = Path(__file__).resolve().parents[5] / "Docs" / "Niches" / "AMN-15_English-Learning-System" / "Channel" / "characters"
        src = FileCharacterBundleSource(char_root)
        gemma = src.load("gemma")
        cap = src.load("cap")
        self.assertEqual(gemma.profile.height_cm, 164.0)
        self.assertEqual(cap.profile.height_cm, 182.0)

        comp = Composition(320, 180, 24, 2.0)
        plate = Picture(Image.new("RGBA", (320, 180), (45, 55, 70, 255)), (20, 20, 24))
        bubble_pic = Picture(Image.new("RGBA", (90, 40), (255, 252, 244, 255)), (0, 0, 0))
        motion = MasterFrameMotionLayer(plate, Span(0.0, 2.0), motion_kind="breath", source="MasterFrame")
        bubble = ExtractedBubbleOverlayLayer(
            bubble_pic,
            SpeechBubbleSpec("extracted_overlay", "I didn't mean to!", (0.6, 0.15, 0.92, 0.45), overlay_image_path=Path("b.png")),
            Span(0.0, 1.0),
            target_phrase_span=Span(0.1, 0.9),
        )
        hold = DeadpanHoldLayer(Span(1.0, 2.0), min_silence_seconds=1.0)
        scene = LayeredScene("S2_Demo", comp, (motion, bubble, hold))

        findings = RuleLinter([SplitAttentionRule()]).run(scene)
        self.assertEqual(findings, [])

        canvas = PillowCanvas((320, 180), (0, 0, 0))
        img = scene.frame(0.5, make_ctx())
        self.assertEqual(img.size, (320, 180))
        _ = canvas

    def test_vk160_all_six_amn15_bundles_load_and_preserve_height_order(self):
        """EPIC-040G CR-1: all 6 AMN-15 bundles load, ref_plates exist, and height_cm matches BP-20 order."""
        char_root = Path(__file__).resolve().parents[5] / "Docs" / "Niches" / "AMN-15_English-Learning-System" / "Channel" / "characters"
        src = FileCharacterBundleSource(char_root)
        expected_order = ("libby", "gemma", "rio", "leo", "cap", "archer")
        self.assertEqual(set(src.list_ids()), set(expected_order))
        bundles = [src.load(cid) for cid in expected_order]
        heights = [b.profile.height_cm for b in bundles]
        self.assertEqual(heights, sorted(heights))
        self.assertEqual(heights, [160.0, 164.0, 170.0, 179.0, 182.0, 187.0])
        for b in bundles:
            self.assertGreaterEqual(b.profile.heads_tall, 7.25)
            self.assertLessEqual(b.profile.heads_tall, 7.75)
            self.assertTrue(b.profile.ref_plate_paths)
            for plate in b.profile.ref_plate_paths:
                self.assertTrue(plate.is_file(), f"missing ref plate: {plate}")
