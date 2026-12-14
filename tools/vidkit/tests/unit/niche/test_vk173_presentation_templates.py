"""Unit tests for VK-173 TPL-01..08 and PL-01 HTML template builder."""
from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from vidkit.core import VidkitError
from vidkit.niche import Amn15PresentationBuilder


def _episode_two_items() -> dict:
    return {
        "schema": "amn15-episode-learning/1",
        "publication": {
            "channel_name": "The Corner Stories",
            "series_title": "The Corner Notebook",
            "episode_number": 1,
            "episode_title": "Weekend Plans",
            "slug": "weekend-plans",
            "level_range": "A2-B1",
            "visual_mode": "hybrid",
            "cast": ["gemma", "cap"],
            "booklet_url": "https://example.org/ep01",
        },
        "story_recap": {"mode": "panel_strip", "panels": []},
        "learning_items": [
            {
                "phrase": "Something came up.",
                "meaning_en": "An unexpected event happened.",
                "note_variant": "before_after",
                "before_after": {"before": "Free", "after": "Busy"},
                "wait_sec": 4.0,
            },
            {
                "phrase": "Let's play it by ear.",
                "meaning_en": "Let's decide as we go.",
                "note_variant": "usage_note",
                "usage_note": "Friendly and flexible.",
                "wait_sec": 3.5,
            },
        ],
        "your_turn": {
            "prompt_en": "Are we still on for lunch?",
            "one_natural_reply": "Can we take a rain check?",
            "wait_sec": 5.0,
        },
        "passive_listening": {
            "environment_image": "environments/env-01.jpg",
            "speakers": [
                {"character": "gemma", "sprite_image": "gemma.png"},
                {"character": "cap", "sprite_image": "cap.png"},
            ],
            "lines": [{"speaker": "gemma", "text": "Something came up."}],
        },
        "closure": {
            "summary_title": "Things to Remember",
            "booklet_cta_text": "Get your free illustrated notebook!",
            "callback_line": "See you at the corner table!",
        },
    }


class TestVk173PresentationTemplates(unittest.TestCase):
    def test_vk173_builds_all_templates_and_dynamic_item_count(self) -> None:
        """VK-173: build TPL-01..08 and PL-01 with dynamic learning_items."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            builder = Amn15PresentationBuilder(root)
            with self.assertRaises(VidkitError):
                builder.build_frames(_episode_two_items(), root, 640, 360, strict_production=True)
            frames = builder.build_frames(_episode_two_items(), root, 640, 360, strict_production=False)
            templates = {f["template"] for f in frames}
            for expected in ("TPL-01", "TPL-02", "TPL-03", "TPL-04", "TPL-05", "TPL-06", "TPL-07", "TPL-08", "PL-01"):
                self.assertIn(expected, templates)
            tpl06 = next(f for f in frames if f["template"] == "TPL-06")
            self.assertIn("Something came up.", tpl06["html"])
            self.assertIn("Let&#x27;s play it by ear.", tpl06["html"])
            tpl05_states = [f["state"] for f in frames if f["template"] == "TPL-05"]
            self.assertEqual(tpl05_states, ["question", "hold", "one_natural_reply"])
