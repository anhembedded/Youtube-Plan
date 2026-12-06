"""VK-173 real-browser paper geometry for the Pilot 01 owner review."""
from pathlib import Path
import tempfile
import unittest

from PIL import Image

from tests.unit.niche.test_vk173_presentation_templates import _episode_two_items
from vidkit.core import VidkitError
from vidkit.niche import Amn15PresentationBuilder
from vidkit.project.impl.chrome_html_renderer import ChromeHtmlRenderer


class TestPaperFit(unittest.TestCase):
    def test_vk173_all_states_render_or_reject_oversized_text(self):
        """VK-173: Chrome measures question, hold and reply without silent clipping."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            episode = _episode_two_items()
            builder = Amn15PresentationBuilder(root)
            renderer = ChromeHtmlRenderer()
            for text in ("Short.", "I'd love to, but something came up.\nCan I take a rain check?", "Word " * 34):
                episode["your_turn"]["prompt"] = text
                episode["your_turn"]["one_natural_reply"] = text
                frames = builder.build_frames(episode, root, 1920, 1080, False)
                for frame in (f for f in frames if f["template"] == "TPL-05"):
                    target = root / f"{len(text)}_{frame['id']}.png"
                    renderer.render_png(frame["html"], target, 1920, 1080)
                    with Image.open(target) as im:
                        self.assertEqual(im.size, (1920, 1080))
            episode["your_turn"]["one_natural_reply"] = "W" * 240
            with self.assertRaises(VidkitError) as ctx:
                builder.build_frames(episode, root, 1920, 1080, False)
            self.assertIn("shorten or split", str(ctx.exception))
