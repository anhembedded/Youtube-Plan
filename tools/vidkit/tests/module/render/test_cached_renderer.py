import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeStopwatch, FlatLayer, RecordingEncoder, make_ctx
from tests.fakes.segments import MemorySegmentStore
from vidkit.core import Composition, PillowFrameBlender, SmoothStep, VidkitError
from vidkit.render import CachedSceneRenderer, FrameSceneRenderer, RenderError
from vidkit.scene import Crossfade, Join, LayeredScene, ReflectiveFingerprinter, SequentialScene, Slot

COMP = Composition(8, 8, 10, 1.0)


def video(colours=((10, 0, 0), (0, 20, 0)), join=0):
    scenes = [LayeredScene(f"SC-{i + 1}", Composition(8, 8, 10, 0.5), (FlatLayer(c, (0.0, 5.0)),)) for i, c in enumerate(colours)]
    return SequentialScene("V", COMP, scenes, [Slot(0, 5), Slot(5, 5)], [Join(join, Crossfade(PillowFrameBlender()) if join else None)], SmoothStep() if join else None)


def run(renderer, sc):
    enc = RecordingEncoder()
    with tempfile.TemporaryDirectory() as tmp:
        renderer.render(sc, make_ctx(), enc, None, Path(tmp) / "o.bin")
    return enc.frames


def cached(store, verify=False, salt="s"):
    source = FrameSceneRenderer(FakeStopwatch())
    return CachedSceneRenderer(FakeStopwatch(), source, store, ReflectiveFingerprinter(), salt, 1 << 30, verify)


class TestCachedRenderer(unittest.TestCase):
    def test_a_warm_build_gives_the_same_frames_and_reads_every_scene_from_the_store(self):
        """VK-147, VK-148: the second build draws nothing, and its frames equal an uncached build byte for byte."""
        store, plain = MemorySegmentStore(), run(FrameSceneRenderer(FakeStopwatch()), video())
        self.assertEqual(run(cached(store), video()), plain)
        self.assertEqual(len(store.segments), 2)
        warm = cached(store)
        self.assertEqual(run(warm, video()), plain)
        self.assertEqual([p["cached"] for p in warm.plan], [True, True])
        self.assertEqual(len(store.reads), 2)

    def test_editing_one_scene_redraws_only_that_scene(self):
        """VK-147: a colour changed in SC-2 keeps the segment of SC-1 and draws a new one for SC-2."""
        store = MemorySegmentStore()
        run(cached(store), video())
        r = cached(store)
        frames = run(r, video(((10, 0, 0), (0, 99, 0))))
        self.assertEqual([p["cached"] for p in r.plan], [True, False])
        self.assertEqual(frames, run(FrameSceneRenderer(FakeStopwatch()), video(((10, 0, 0), (0, 99, 0)))))

    def test_the_join_into_a_scene_is_part_of_its_key_and_changes_the_neighbour_only_through_it(self):
        """VK-146: with a 2-frame join the key of SC-2 holds SC-1 too, so editing SC-1 redraws both; SC-1 alone stays when only SC-2 changes."""
        store = MemorySegmentStore()
        run(cached(store), video(join=2))
        r = cached(store)
        run(r, video(((11, 0, 0), (0, 20, 0)), join=2))
        self.assertEqual([p["cached"] for p in r.plan], [False, False])
        r2 = cached(store)
        run(r2, video(((11, 0, 0), (0, 21, 0)), join=2))
        self.assertEqual([p["cached"] for p in r2.plan], [True, False])

    def test_a_different_salt_misses_every_segment(self):
        """VK-147: a changed library version, quality or theme (the salt) never reuses an old segment."""
        store = MemorySegmentStore()
        run(cached(store, salt="a"), video())
        r = cached(store, salt="b")
        run(r, video())
        self.assertEqual([p["cached"] for p in r.plan], [False, False])

    def test_verify_mode_draws_everything_and_fails_on_a_segment_that_differs(self):
        """VK-148, N1: a stored segment that no longer equals the drawn frame is deleted before the build stops."""
        store = MemorySegmentStore()
        run(cached(store), video())
        run(cached(store, verify=True), video())
        key = next(iter(store.segments))
        store.segments[key][2] = b"\x00" * len(store.segments[key][2])
        with self.assertRaises(RenderError) as cm:
            run(cached(store, verify=True), video())
        self.assertIn("--scene-cache on", str(cm.exception))
        self.assertFalse(store.contains(key))

    def test_verify_mode_evicts_a_segment_that_ends_before_the_expected_frame_count(self):
        """VK-148, N1: a truncated segment is removed so the next ordinary build can render it again."""
        store = MemorySegmentStore()
        run(cached(store), video())
        key = next(iter(store.segments))
        store.segments[key] = store.segments[key][:1]
        with self.assertRaises(RenderError):
            run(cached(store, verify=True), video())
        self.assertFalse(store.contains(key))

    def test_a_failure_while_drawing_leaves_no_segment(self):
        """VK-147: a segment is stored only after its last frame, so a crash in the middle never leaves half a scene."""
        store = MemorySegmentStore()
        sc = video()
        sc.scenes[1].layers[0].draw = lambda *a, **k: (_ for _ in ()).throw(ValueError("boom"))
        with self.assertRaises(Exception):
            run(cached(store), sc)
        self.assertEqual(len(store.segments), 1)

class _UnreadableStore(MemorySegmentStore):
    """A stored segment that cannot be decoded (a truncated file): `read` raises a core error, as the ffmpeg store does."""

    def read(self, key, composition, frames):
        raise VidkitError(f"scene segment {key} has fewer than {frames} frames", fix="delete it and build again")


class TestRegressionUnreadableSegment(unittest.TestCase):
    def test_regression_unreadable_segment_is_deleted_and_the_next_build_draws_it(self):
        """EPIC-039I review (2026-12-03): a truncated segment raised an error that skipped `delete`, so every later build failed the same way; now the key is deleted with or without verify."""
        for verify in (False, True):
            store = MemorySegmentStore()
            run(cached(store), video())
            keys = list(store.segments)
            bad = _UnreadableStore()
            bad.segments = dict(store.segments)
            with self.assertRaises(RenderError) as caught:
                run(cached(bad, verify=verify), video())
            self.assertTrue(caught.exception.fix, verify)
            self.assertLess(len(bad.segments), len(keys), verify)             # the damaged key is gone
            plain = run(FrameSceneRenderer(FakeStopwatch()), video())
            healthy = MemorySegmentStore()                                      # the same folder, read by a store that can decode what is left
            healthy.segments = bad.segments
            self.assertEqual(run(cached(healthy), video()), plain, verify)     # the next build draws what is missing


class _StoppingEncoder(RecordingEncoder):
    def encode(self, frames, composition, audio, out):
        for i, _ in enumerate(frames):
            if i == 2:
                break                      # an encoder that stops early
        self.calls.append(out)


class TestRegressionPruneAfterEarlyStop(unittest.TestCase):
    def test_regression_the_store_is_pruned_even_when_the_encoder_stops_early(self):
        """Independent review of EPIC-039 D (M4, 2026-12-03): `prune` ran only after the loop, so an encoder that stopped early left the store over its limit."""
        store, renderer = MemorySegmentStore(), cached(MemorySegmentStore())
        renderer = CachedSceneRenderer(FakeStopwatch(), FrameSceneRenderer(FakeStopwatch()), store, ReflectiveFingerprinter(), "s", 123, False)
        with tempfile.TemporaryDirectory() as tmp:
            renderer.render(video(), make_ctx(), _StoppingEncoder(), None, Path(tmp) / "o.bin")
        self.assertEqual(store.pruned, [123])


if __name__ == "__main__":
    unittest.main()
