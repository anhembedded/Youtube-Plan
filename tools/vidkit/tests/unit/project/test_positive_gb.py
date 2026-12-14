"""`--scene-cache-gb` accepts only a size above 0 (independent review of EPIC-039 D, M3, 2026-12-03)."""
import argparse
import unittest

from vidkit.project.impl.scene_cache_wiring import positive_gb


class TestPositiveGb(unittest.TestCase):
    def test_regression_zero_negative_and_words_are_refused(self):
        """Independent review of EPIC-039 D (M3, 2026-12-03): 0 emptied the cache after every build and a negative number meant no limit."""
        self.assertEqual(positive_gb("8"), 8.0)
        for bad in ("0", "-1", "abc", "nan"):
            with self.subTest(bad), self.assertRaises(argparse.ArgumentTypeError):
                positive_gb(bad)


if __name__ == "__main__":
    unittest.main()
