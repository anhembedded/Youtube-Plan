"""Shared contract test for MotionCache implementations (VK-47, VK-91, VK-95)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tests.contracts import check_samples
from tests.fakes.doubles import FakeMotionRenderer, RecordingReporter
from vidkit.core import MotionCache
from vidkit.media import ContentAddressedMotionCache, FallbackMotionCache

REQUEST = {
    "component": "HistoricalMap",
    "width": 8,
    "height": 6,
    "fps": 10.0,
    "frames": 4,
    "alpha": "opaque",
    "props": {},
    "theme_pack": {"theme": {"accent": [1, 2, 3]}},
}


def _make_primary(tmp: Path) -> ContentAddressedMotionCache:
    return ContentAddressedMotionCache(tmp / "primary", FakeMotionRenderer(), keep_recent_seconds=0.0)


def _make_fallback(tmp: Path) -> FallbackMotionCache:
    primary = ContentAddressedMotionCache(tmp / "primary", FakeMotionRenderer(), keep_recent_seconds=0.0)
    fallback = ContentAddressedMotionCache(tmp / "fallback", FakeMotionRenderer(), keep_recent_seconds=0.0)
    return FallbackMotionCache(primary, fallback, RecordingReporter())


SAMPLES = {
    ContentAddressedMotionCache: lambda: _make_primary,
    FallbackMotionCache: lambda: _make_fallback,
}


class TestMotionCacheContract(unittest.TestCase):
    def test_every_motion_cache_satisfies_contract(self) -> None:
        """VK-47, VK-91, VK-95: every MotionCache resolves sequences/stills deterministically and respects pinned entries on prune."""
        for cls, make in check_samples(self, MotionCache, SAMPLES):
            with self.subTest(cls.__name__), tempfile.TemporaryDirectory() as tmp:
                cache = make(Path(tmp))
                folder1 = cache.resolve_sequence(REQUEST)
                folder2 = cache.resolve_sequence(REQUEST)
                self.assertEqual(folder1, folder2)
                self.assertTrue(any(folder1.glob("*.png")), "resolved folder must contain PNG files")

                still3 = cache.resolve_still(REQUEST, 3)
                self.assertEqual(still3.parent, folder1)
                self.assertEqual(still3.name, "000003.png")
                still_neg = cache.resolve_still(REQUEST, -1)
                self.assertEqual(still_neg.name, "000000.png")

                pruned_noop = cache.prune()
                self.assertIsInstance(pruned_noop, int)
                self.assertEqual(pruned_noop, 0)
                self.assertTrue(folder1.is_dir())

                pruned_pinned = cache.prune(max_entries=0, pinned=[folder1])
                self.assertIsInstance(pruned_pinned, int)
                self.assertGreaterEqual(pruned_pinned, 0)
                self.assertTrue(folder1.is_dir(), "pinned folder must not be removed by prune")
