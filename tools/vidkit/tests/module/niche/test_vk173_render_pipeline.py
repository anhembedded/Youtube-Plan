"""Module test for VK-173 & VK-174 presentation + booklet render pipeline."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from tests.fakes.fake_html_renderer import FakeHtmlRenderer
from tests.unit.niche.test_vk172_episode_learning_contract import _sample_episode
from vidkit.niche import Amn15BookletBuilder, Amn15PresentationBuilder, JsonEpisodeLearningLoader
from vidkit.project.impl.chrome_html_renderer import PillowPdfBookletWriter
from vidkit.project.impl.video_presentation_cli import StandardPresentationCommand


class TestVk173RenderPipeline(unittest.TestCase):
    def test_vk173_vk174_command_renders_video_plates_booklet_pdf_and_index(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ep_path = root / "episode-learning.json"
            ep_path.write_text(json.dumps(_sample_episode()), encoding="utf-8")
            out_dir = root / "out"
            fake_renderer = FakeHtmlRenderer()
            cmd = StandardPresentationCommand(
                JsonEpisodeLearningLoader(),
                Amn15PresentationBuilder(root),
                Amn15BookletBuilder(root),
                fake_renderer,
                PillowPdfBookletWriter(),
            )
            res = cmd.run(ep_path, root, out_dir, (640, 360), (600, 850), strict_production=False)
            self.assertEqual(len(res["booklet_pages"]), 6)
            pdf_bytes = Path(res["booklet_pdf"]).read_bytes()
            self.assertIn(b"/FlateDecode", pdf_bytes)
            self.assertNotIn(b"/DCTDecode", pdf_bytes)
            self.assertTrue(Path(res["booklet_index"]).exists())
            self.assertGreaterEqual(len(res["video_frames"]), 10)
            self.assertEqual(len(fake_renderer.calls), len(res["video_frames"]) + 6)
