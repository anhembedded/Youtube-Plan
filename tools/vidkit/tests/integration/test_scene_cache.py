import os
import tempfile
import time
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeStopwatch, FlatLayer, RecordingEncoder, make_ctx
from vidkit.core import Composition
from vidkit.media import Ffv1SegmentStore
from vidkit.render import CachedSceneRenderer, FrameSceneRenderer
from vidkit.scene import Join, LayeredScene, ReflectiveFingerprinter, SequentialScene, Slot

COMP = Composition(16, 12, 10, 1.0)


def video(colours=((200, 10, 30), (5, 250, 9))):
    scenes = [LayeredScene(f"SC-{i + 1}", Composition(16, 12, 10, 0.5), (FlatLayer(c, (0.0, 5.0)),)) for i, c in enumerate(colours)]
    return SequentialScene("V", COMP, scenes, [Slot(0, 5), Slot(5, 5)], [Join(0)], None)


def run(renderer, sc):
    enc = RecordingEncoder()
    with tempfile.TemporaryDirectory() as tmp:
        renderer.render(sc, make_ctx(), enc, None, Path(tmp) / "o.bin")
    return enc.frames


class TestFfv1SegmentStore(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Ffv1SegmentStore(Path(self.tmp.name))

    def tearDown(self):
        self.tmp.cleanup()

    def cached(self, verify=False):
        return CachedSceneRenderer(FakeStopwatch(), FrameSceneRenderer(FakeStopwatch()), self.store, ReflectiveFingerprinter(), "s", 1 << 30, verify)

    def test_frames_read_back_from_ffv1_equal_the_drawn_frames_byte_for_byte(self):
        """VK-147, VK-148: a cold build stores two segments, a warm build reads them back, and both give the frames of an uncached build."""
        plain = run(FrameSceneRenderer(FakeStopwatch()), video())
        self.assertEqual(run(self.cached(), video()), plain)
        self.assertEqual(len(list(Path(self.tmp.name).glob("*.mkv"))), 2)
        warm = self.cached()
        self.assertEqual(run(warm, video()), plain)
        self.assertEqual([p["cached"] for p in warm.plan], [True, True])
        self.assertEqual(run(self.cached(verify=True), video()), plain)

    def test_prune_removes_the_oldest_segments_first_and_clear_removes_all(self):
        """VK-147: with a limit below the total the least recently used file goes first; clear empties the folder."""
        run(self.cached(), video())
        files = sorted(Path(self.tmp.name).glob("*.mkv"))
        old, new = files
        os.utime(old, (time.time() - 100, time.time() - 100))
        total = sum(p.stat().st_size for p in files)
        freed = self.store.prune(total - 1)
        self.assertGreater(freed, 0)
        self.assertFalse(old.exists())
        self.assertTrue(new.exists())
        self.store.clear()
        self.assertEqual(list(Path(self.tmp.name).glob("*.mkv*")), [])

    def test_an_interrupted_write_leaves_no_segment_behind(self):
        """VK-147: aborting a writer removes its .part file and never stores a key."""
        from vidkit.media import MediaError  # noqa: F401
        w = self.store.writer("abc", COMP)
        w.write(b"\x00" * (16 * 12 * 3))
        w.abort()
        self.assertFalse(self.store.contains("abc"))
        self.assertEqual(list(Path(self.tmp.name).iterdir()), [])
