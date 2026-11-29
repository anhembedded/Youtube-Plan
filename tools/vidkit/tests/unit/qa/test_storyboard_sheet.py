"""Unit tests for PillowStoryboardSheet (D-180, VK-101)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.qa import PillowStoryboardSheet


class TestStoryboardSheet(unittest.TestCase):
    """VK-101: verify 24-tile pagination and optional estimated-timing banner."""

    def test_25_frames_make_two_pages_and_the_banner_is_drawn(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            frames = []
            for idx in range(25):
                p = root / f"f_{idx}.png"
                Image.new("RGB", (108, 192), (30, 80, 140)).save(p)
                frames.append((p, f"SC-{idx + 1} · {idx:.1f} s"))

            with_banner = PillowStoryboardSheet().make(frames, root / "est", "ESTIMATED TIMING - not the voice (3.8 syllables/s)")
            self.assertEqual([p.name for p in with_banner], ["storyboard_01.png", "storyboard_02.png"])
            with Image.open(with_banner[0]) as p1:
                self.assertEqual(p1.getpixel((2, 2)), (150, 32, 32))

            no_banner = PillowStoryboardSheet().make(frames[:2], root / "real", None)
            self.assertEqual([p.name for p in no_banner], ["storyboard_01.png"])
            with Image.open(no_banner[0]) as p1:
                self.assertNotEqual(p1.getpixel((2, 2)), (150, 32, 32))
