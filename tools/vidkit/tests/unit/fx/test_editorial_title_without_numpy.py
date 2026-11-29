"""Tests for EditorialTitle pure-Pillow fallback when numpy is unavailable (D-116)."""
from __future__ import annotations

import sys
import unittest
from unittest import mock

from vidkit.fx.impl.editorial_title import EditorialTitle


class TestEditorialTitleWithoutNumpy(unittest.TestCase):
    def test_scrim_without_numpy_is_centred_and_fades_out(self) -> None:
        """D-116: EditorialTitle scrim works when numpy cannot be imported, peaking at center and fading to 0 at corners."""
        with mock.patch.dict(sys.modules, {"numpy": None}):
            alpha = EditorialTitle._scrim_alpha(200, 100, 1.0)
        self.assertEqual(alpha.mode, "L")
        self.assertEqual(alpha.size, (200, 100))
        center = alpha.getpixel((100, 50))
        self.assertGreaterEqual(center, 140)
        self.assertLessEqual(center, 145)
        for corner in ((0, 0), (199, 0), (0, 99), (199, 99)):
            self.assertEqual(alpha.getpixel(corner), 0, f"corner {corner} should be 0")

    def test_pillow_scrim_is_close_to_numpy(self) -> None:
        """D-116: Pillow fallback scrim stays within mean absolute difference <= 3 of numpy path."""
        try:
            import numpy as np  # noqa: F401
        except ImportError:
            self.skipTest("numpy not installed")
        expected = EditorialTitle._scrim_alpha(300, 120, 1.0)
        actual = EditorialTitle._scrim_alpha_pillow(300, 120, 1.0)
        diffs = [abs(a - b) for a, b in zip(expected.tobytes(), actual.tobytes())]
        mean_diff = sum(diffs) / len(diffs)
        self.assertLessEqual(mean_diff, 3.0)
