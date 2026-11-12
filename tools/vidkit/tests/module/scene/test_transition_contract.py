import unittest

from PIL import Image

from tests.contracts import check_samples
import vidkit.fx  # noqa: F401  (loads SoftOpen and Wipe)
from vidkit.core import PillowFrameBlender
from vidkit.fx import SoftOpen, Wipe
from vidkit.scene import Crossfade, Transition

SAMPLES = {Crossfade: lambda: Crossfade(PillowFrameBlender()), SoftOpen: lambda: SoftOpen(PillowFrameBlender()), Wipe: Wipe}
A, B = Image.new("RGBA", (24, 32), (200, 40, 40, 255)), Image.new("RGBA", (24, 32), (40, 60, 200, 255))


class TestEveryTransition(unittest.TestCase):
    def test_every_transition_satisfies_the_contract(self):
        """VK-47, VK-11: each registered transition gives exactly the first frame at u = 0 and the second at u = 1, an opaque frame of the same size in
        between, and refuses frames of different sizes at every u (not only at some)."""
        for cls, t in check_samples(self, Transition, SAMPLES):
            with self.subTest(cls.__name__):
                self.assertTrue(t.blend(A, B, 0.0).tobytes() == A.tobytes() and t.blend(A, B, 1.0).tobytes() == B.tobytes())
                for u in (0.1, 0.5, 0.9):
                    mid = t.blend(A, B, u)
                    self.assertEqual(mid.size, A.size)
                    self.assertTrue(all(mid.getpixel((x, y))[3] == 255 for x in (0, 12, 23) for y in (0, 16, 31)))
                    with self.assertRaises(ValueError):
                        t.blend(A, Image.new("RGBA", (10, 10)), u)
