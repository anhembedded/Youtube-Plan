"""Unit tests for VK-172 episode-learning.json loader and validator."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from vidkit.core import VidkitError
from vidkit.niche import JsonEpisodeLearningLoader


def _sample_episode() -> dict:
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
                "phrase": "Can we take a rain check?",
                "meaning_en": "Can we do this another time?",
                "note_variant": "before_after",
                "before_after": {"before": "Fri 6 PM", "after": "Sat 10 AM"},
            }
        ],
        "your_turn": {
            "prompt_en": "Hey, are we still on for lunch today?",
            "one_natural_reply": "Something came up — can we take a rain check?",
            "wait_sec": 5.0,
        },
        "passive_listening": {
            "environment_image": "environments/env-01_corner-cafe-morning_a.jpg",
            "speakers": [],
            "lines": [{"speaker": "gemma", "text": "Can we take a rain check?"}],
        },
        "closure": {"summary_title": "Things to Remember"},
    }


class TestVk172EpisodeLearningContract(unittest.TestCase):
    def test_regression_media_paths_are_not_public_learning_text(self) -> None:
        """VK-172: EPIC-042E Owner Review canonical image paths carry internal IDs."""
        episode = _sample_episode()
        episode['learning_items'][0]['visual_example'] = {'image': 'images/MF-03B_cap.jpg', 'caption': 'Friday night'}
        loader = JsonEpisodeLearningLoader()
        self.assertEqual(loader.validate(episode), [])
        episode['learning_items'][0]['visual_example']['caption'] = 'MF-03B Friday night'
        self.assertTrue(any('caption' in error for error in loader.validate(episode)))

    def test_vk172_accepts_valid_payload_and_rejects_internal_ids(self) -> None:
        """VK-172: validate episode-learning.json and reject internal IDs."""
        loader = JsonEpisodeLearningLoader()
        valid = _sample_episode()
        self.assertEqual(loader.validate(valid), [])
        bad = _sample_episode()
        bad["publication"]["series_title"] = "AMN-15 Notebook"
        errs = loader.validate(bad)
        self.assertTrue(any("AMN-15" in e for e in errs))

    def test_vk172_load_raises_vidkit_error_on_invalid_file(self) -> None:
        loader = JsonEpisodeLearningLoader()
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "episode-learning.json"
            p.write_text(json.dumps({"schema": "bad"}), encoding="utf-8")
            with self.assertRaises(VidkitError):
                loader.load(p)
