"""VK-95, VK-96: the cache is trimmed by size but never loses a pinned sequence, and renderer settings are part of the key."""
import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import RecordingReporter
from vidkit.media import ContentAddressedMotionCache, MediaError, RemotionMotionRenderer


class TestMotionCacheBudget(unittest.TestCase):
    def make(self, root: Path, name: str, stamp: int, size: int) -> Path:
        folder = root / name
        folder.mkdir(parents=True)
        (folder / "done.txt").write_text("x", encoding="utf-8")
        (folder / "last_used.txt").write_text(str(stamp), encoding="utf-8")
        (folder / "000000.png").write_bytes(b"0" * size)
        return folder

    def test_regression_a_build_never_loses_its_own_sequences_to_the_trim(self):
        """VK-95: incident of VP-022 (2026-11-29): the count cap pruned after every render could drop a sequence the same build still needed."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old_pinned, middle, new = (self.make(root, n, s, 1000) for n, s in (("a", 1), ("b", 2), ("c", 3)))
            cache = ContentAddressedMotionCache(root, None)
            self.assertEqual(cache.prune(max_bytes=2100, pinned=(old_pinned,)), 1)
            self.assertEqual([p.exists() for p in (old_pinned, middle, new)], [True, False, True])
            self.assertEqual(cache.prune(max_bytes=0, pinned=(old_pinned, new)), 0)
            self.assertEqual(cache.prune(), 0)
            self.assertEqual(cache.prune(max_entries=1), 1)
            self.assertEqual([p.exists() for p in (old_pinned, new)], [False, True])

    def test_gl_backend_is_validated_keyed_and_falls_back_to_null_once(self):
        """VK-96: the backend is a constructor argument and part of the render settings; a failing backend is retried with null and reported."""
        self.assertEqual(RemotionMotionRenderer(Path("r"), gl="angle").render_settings(), {"gl": "angle"})
        with self.assertRaises(MediaError):
            RemotionMotionRenderer(Path("r"), gl="fast")
        calls, reporter = [], RecordingReporter()

        class Flaky(RemotionMotionRenderer):
            def _call_bridge(self, mode, request, out_path, frame, gl):
                calls.append(gl)
                if gl != "null":
                    raise MediaError("no GPU")

        Flaky(Path("r"), gl="angle", reporter=reporter)._run_bridge("still", {}, Path("o.png"))
        self.assertEqual((calls, len(reporter.warns)), (["angle", "null"], 1))


if __name__ == "__main__":
    unittest.main()
