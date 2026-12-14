"""Unit tests for VK-174 BK-01..06 booklet builder and index.html."""
from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from vidkit.core import VidkitError
from vidkit.niche import Amn15BookletBuilder


class TestVk174BookletBuilder(unittest.TestCase):
    def test_vk174_builds_six_pages_and_responsive_index(self) -> None:
        """VK-174: build BK-01..06 portrait pages and responsive index.html."""
        episode = {
            "publication": {
                "channel_name": "The Corner Stories",
                "series_title": "The Corner Notebook",
                "episode_number": 1,
                "episode_title": "Weekend Plans",
                "level_range": "A2-B1",
            },
            "learning_items": [
                {"phrase": "Rain check", "meaning_en": "Reschedule for later", "note_variant": "visual_meaning"}
            ],
            "your_turn": {"prompt_en": "Are we still on?", "one_natural_reply": "Let's play it by ear."},
            "closure": {},
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            builder = Amn15BookletBuilder(root)
            with self.assertRaises(VidkitError):
                builder.build_pages(episode, root, 600, 850, strict_production=True)
            pages = builder.build_pages(episode, root, 600, 850, strict_production=False)
            self.assertEqual([p["id"] for p in pages], ["BK-01", "BK-02", "BK-03", "BK-04", "BK-05", "BK-06"])
            idx_html = builder.build_index_html(episode, [p["filename"] for p in pages], "booklet.pdf")
            self.assertIn("booklet.pdf", idx_html)
            self.assertIn("bk-06_answer-key.png", idx_html)
            self.assertNotIn("AMN-15", idx_html)
