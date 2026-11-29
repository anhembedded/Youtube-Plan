"""VK-95, VK-96: the cache is trimmed by size but never loses a sequence a build may use, renderer settings are part of the key and a fallback has its own key."""
import tempfile
import time
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeMotionRenderer, RecordingReporter
from vidkit.media import ContentAddressedMotionCache, EncodeProfile, FallbackMotionCache, FfmpegCommandBuilder, MediaError, RemotionMotionRenderer, ToolNotFound
from vidkit.core import Composition

REQUEST = {"component": "HistoricalMap", "width": 8, "height": 6, "fps": 10.0, "frames": 1, "alpha": "opaque", "props": {}, "theme_pack": {"theme": {"accent": [1, 2, 3]}}}


class _Backend(FakeMotionRenderer):
    def __init__(self, gl, error=None):
        super().__init__()
        self.gl, self.error = gl, error

    def render_settings(self):
        return {"gl": self.gl}

    def render_sequence(self, request, output_dir):
        if self.error:
            raise self.error
        return super().render_sequence(request, output_dir)


class TestMotionCacheBudget(unittest.TestCase):
    def make(self, root: Path, name: str, stamp: int, size: int) -> Path:
        folder = root / name
        folder.mkdir(parents=True)
        (folder / "done.txt").write_text("x", encoding="utf-8")
        (folder / "last_used.txt").write_text(str(stamp), encoding="utf-8")
        (folder / "000000.png").write_bytes(b"0" * size)
        return folder

    def test_regression_a_build_never_loses_its_own_sequences_to_the_trim(self):
        """VK-95: incident of VP-022 (2026-11-29): resolving a sequence pruned the cache by count, so a long build could drop a sequence it still needed."""
        with tempfile.TemporaryDirectory() as tmp:
            cache = ContentAddressedMotionCache(Path(tmp), FakeMotionRenderer(), keep_recent_seconds=0)
            made = [cache.resolve_sequence({**REQUEST, "props": {"n": n}}) for n in range(70)]
            self.assertEqual([p.is_dir() for p in made], [True] * 70)

    def test_the_trim_goes_by_size_and_keeps_pinned_sequences(self):
        """VK-95: the oldest unpinned sequences go first until the size fits."""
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

    def test_regression_a_sequence_another_build_used_just_now_is_kept(self):
        """VK-95: incident of the 2026-11-29 review: a second build trimmed the sequences a running build was drawing from."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old, fresh = self.make(root, "old", 1, 10), self.make(root, "fresh", time.time_ns(), 10)
            self.assertEqual(ContentAddressedMotionCache(root, None).prune(max_bytes=0), 1)
            self.assertEqual((old.exists(), fresh.exists()), (False, True))

    def test_renderer_settings_are_part_of_the_cache_key(self):
        """VK-96: the same request drawn with another backend is another sequence."""
        with tempfile.TemporaryDirectory() as tmp:
            a, b = (ContentAddressedMotionCache(Path(tmp), _Backend(gl)).resolve_sequence(REQUEST) for gl in ("angle", "null"))
            self.assertNotEqual(a, b)

    def test_regression_fallback_frames_are_never_filed_under_the_failed_backend(self):
        """VK-96: incident of the 2026-11-29 review: after a failed angle render, null frames were stored under the angle key and reused as angle."""
        with tempfile.TemporaryDirectory() as tmp:
            reporter, folder = RecordingReporter(), Path(tmp)
            broken, plain = _Backend("angle", MediaError("no GPU")), _Backend("null")
            cache = FallbackMotionCache(ContentAddressedMotionCache(folder, broken), ContentAddressedMotionCache(folder, plain), reporter)
            drawn = cache.resolve_sequence(REQUEST)
            self.assertEqual((drawn, len(reporter.warns)), (ContentAddressedMotionCache(folder, plain).resolve_sequence(REQUEST), 1))
            broken.error = None
            self.assertNotEqual(cache.resolve_sequence(REQUEST), drawn)
            missing = FallbackMotionCache(ContentAddressedMotionCache(folder, _Backend("egl", ToolNotFound("no node"))), None, reporter)
            with self.assertRaises(ToolNotFound):
                missing.resolve_sequence(REQUEST)

    def test_gl_backend_is_validated_and_the_preview_encoder_is_the_fast_one(self):
        """VK-96, VK-94: an unknown backend is refused; the hardware encoder takes its fastest preset for a preview."""
        self.assertEqual(RemotionMotionRenderer(Path("r"), gl="angle").render_settings(), {"gl": "angle"})
        with self.assertRaises(MediaError):
            RemotionMotionRenderer(Path("r"), gl="fast")
        command = FfmpegCommandBuilder("h264_nvenc").build("ffmpeg", Composition(8, 6, 10, 1.0), None, Path("o.mp4"), EncodeProfile.preview())
        self.assertEqual(command[command.index("-preset") + 1], "p1")


if __name__ == "__main__":
    unittest.main()
