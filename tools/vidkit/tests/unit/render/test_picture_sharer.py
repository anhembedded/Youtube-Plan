import copyreg
import pickle
import unittest
from unittest.mock import MagicMock, patch

from PIL import Image

from vidkit.core import Picture, Reporter
from vidkit.render import NullPictureSharer, SharedMemoryPictureSharer, restore_picture


class FakeReporter(Reporter):
    def __init__(self):
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def info(self, message: str) -> None:
        self.infos.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


class TestPictureSharers(unittest.TestCase):
    def test_null_picture_sharer_leaves_default_pickle_serialization(self):
        pic = Picture(Image.new("RGBA", (10, 10), (255, 0, 0, 255)), (1, 2, 3))
        sharer = NullPictureSharer()
        with sharer.sharing():
            dumped = pickle.dumps(pic)
            restored = pickle.loads(dumped)
            self.assertEqual(restored.backdrop, (1, 2, 3))
            self.assertEqual(restored.image.size, (10, 10))

    def test_shared_memory_sharer_registers_and_cleans_up_dispatch_table(self):
        self.assertNotIn(Picture, copyreg.dispatch_table)
        sharer = SharedMemoryPictureSharer()
        with sharer.sharing():
            self.assertIn(Picture, copyreg.dispatch_table)
        self.assertNotIn(Picture, copyreg.dispatch_table)

    def test_shared_memory_sharer_fallback_on_allocation_error(self):
        """CR-5, Criterion 4: Shared memory allocation failure falls back to standard copy and reports warning via reporter."""
        reporter = FakeReporter()
        pic = Picture(Image.new("RGBA", (10, 10), (0, 255, 0, 255)), (4, 5, 6))
        sharer = SharedMemoryPictureSharer()

        with patch("multiprocessing.shared_memory.SharedMemory", side_effect=OSError("shared memory exhausted")):
            with sharer.sharing(reporter):
                reducer = copyreg.dispatch_table[Picture]
                result = reducer(pic)
                self.assertEqual(result, (Picture, (pic.image, pic.backdrop, pic.array)))
                self.assertTrue(any("shared memory picture allocation failed" in w for w in reporter.warnings))
                self.assertTrue(any("shared memory exhausted" in w for w in reporter.warnings))

    def test_restore_picture_reads_buffer_cleanly(self):
        from multiprocessing import shared_memory
        raw = b"\xff\x00\x00\xff" * 4  # 2x2 RGBA
        shm = shared_memory.SharedMemory(create=True, size=len(raw))
        try:
            shm.buf[:len(raw)] = raw
            pic = restore_picture(shm.name, "RGBA", (2, 2), (10, 20, 30), opaque=True)
            self.assertEqual(pic.image.size, (2, 2))
            self.assertEqual(pic.backdrop, (10, 20, 30))
            try:
                import numpy
                self.assertIsNotNone(pic.array)
            except ImportError:
                self.assertIsNone(pic.array)
        finally:
            shm.unlink()
