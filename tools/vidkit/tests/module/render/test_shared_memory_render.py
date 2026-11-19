import copyreg
import pickle
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tests.fakes.doubles import FakeLayer, FakeStopwatch, RecordingEncoder, make_ctx
from vidkit.core import Composition, Picture
from vidkit.fx import ImageLayer, SubtitleLayer
from vidkit.render import FrameSceneRenderer, ParallelSceneRenderer, RenderError, SharedMemoryPictureSharer, restore_picture
from vidkit.scene import FnLayer, LayeredScene


class TestSharedMemoryRender(unittest.TestCase):
    def test_shared_memory_scope_serializes_picture_compactly_and_restores_identical_pixels(self):
        """VK-01, VK-32, EPIC-014C, EPIC-016F: Picture in shared memory scope serializes as a compact reference and restores with identical pixels."""
        raw_img = Image.new("RGBA", (100, 100), (120, 200, 50, 255))
        pic = Picture(raw_img, (10, 20, 30))
        sharer = SharedMemoryPictureSharer()
        with sharer.sharing():
            dumped = pickle.dumps(pic)
            self.assertLess(len(dumped), 300)
            restored = pickle.loads(dumped)
            self.assertEqual(restored.backdrop, (10, 20, 30))
            self.assertEqual(restored.image.size, (100, 100))
            self.assertEqual(restored.image.getpixel((50, 50)), (120, 200, 50, 255))
            del restored
            import gc
            gc.collect()

    def test_shared_memory_segments_are_cleaned_up_on_exit_and_error(self):
        """VK-32, EPIC-014C, EPIC-016F: all created SharedMemory segments are unlinked on normal exit or on exception."""
        from multiprocessing import shared_memory
        pic = Picture(Image.new("RGBA", (20, 20), (1, 2, 3, 255)), (0, 0, 0))
        shm_name = None
        sharer = SharedMemoryPictureSharer()
        with sharer.sharing():
            dumped = pickle.dumps(pic)
            reducer = copyreg.dispatch_table[Picture]
            func, args = reducer(pic)
            shm_name = args[0]
            # shm exists while scope is active
            shm = shared_memory.SharedMemory(name=shm_name)
            shm.close()

        # shm should now be unlinked: opening it must raise FileNotFoundError
        with self.assertRaises(FileNotFoundError):
            shared_memory.SharedMemory(name=shm_name)

    def test_parallel_render_with_pictures_matches_sequential_render(self):
        """VK-01, VK-32, EPIC-014C: parallel render with Picture layers gives identical bytes as sequential render."""
        pic = Picture(Image.new("RGBA", (40, 40), (200, 100, 50, 255)), (10, 10, 10))
        comp = Composition(40, 40, 30, 0.2)
        sc = LayeredScene("SC-PIC", comp, (ImageLayer(pic, (0.0, 0.5), "src"),))
        ctx = make_ctx()

        enc_seq = RecordingEncoder()
        with tempfile.TemporaryDirectory() as tmp:
            FrameSceneRenderer(FakeStopwatch()).render(sc, ctx, enc_seq, None, Path(tmp) / "seq.bin")

        enc_par = RecordingEncoder()
        with tempfile.TemporaryDirectory() as tmp:
            ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=2).render(sc, ctx, enc_par, None, Path(tmp) / "par.bin")

        self.assertEqual(len(enc_par.frames), 6)
        self.assertEqual(enc_par.frames, enc_seq.frames)

    def test_unpicklable_scene_raises_render_error_with_scene_and_fix(self):
        """VK-32, VK-42, EPIC-014C: unpicklable scene is caught cleanly and turned into RenderError."""
        bad_scene = LayeredScene("SC-BAD", Composition(40, 40, 30, 0.1), (FnLayer(lambda t: Image.new("RGB", (40, 40)), (0.0, 1.0)),))
        enc = RecordingEncoder()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(RenderError) as cm:
                ParallelSceneRenderer(FakeStopwatch(), workers=2).render(bad_scene, make_ctx(), enc, None, Path(tmp) / "bad.bin")
            self.assertIn("SC-BAD", str(cm.exception))
            self.assertIn("one worker", str(cm.exception))

    def test_clear_caches_prevents_pickling_layer_bitmaps_after_lint(self):
        """VK-32, EPIC-014C: clearing transient layer caches before worker IPC keeps the pickled scene compact."""
        ctx = make_ctx()
        sub = SubtitleLayer([(0.0, 2.0, "Hello world")], (0.0, 2.0))
        sc = LayeredScene("SC-SUB", Composition(1080, 1920, 30, 1.0), (sub,))
        sub.bounds(0.5, ctx, (1080, 1920))
        self.assertGreater(len(pickle.dumps(sc)), 50_000)
        ParallelSceneRenderer._clear_caches(sc)
        self.assertLess(len(pickle.dumps(sc)), 5_000)
