import unittest

from tests.fakes.doubles import FakeLayer, make_ctx
from vidkit.core import Composition
from vidkit.scene import LayeredScene


class TestScene(unittest.TestCase):
    def test_scene_frame_is_pure_function_of_t(self):
        """VK-01: a frame rendered alone equals the same frame rendered in a sequence, in any order."""
        scene = LayeredScene("SC-1", Composition(40, 12, 30, 2.0), (FakeLayer(),))
        ctx = make_ctx()
        forward = [scene.frame(t / 10, ctx).tobytes() for t in range(10)]
        backward = [scene.frame(t / 10, ctx).tobytes() for t in reversed(range(10))][::-1]
        alone = scene.frame(0.7, make_ctx()).tobytes()
        self.assertEqual(forward, backward)
        self.assertEqual(forward[7], alone)

    def test_layer_outside_its_span_is_not_drawn(self):
        scene = LayeredScene("SC-1", Composition(40, 12, 30, 2.0), (FakeLayer((1.0, 2.0)),))
        a = scene.frame(0.5, make_ctx()).tobytes()
        empty = LayeredScene("SC-1", Composition(40, 12, 30, 2.0), ()).frame(0.5, make_ctx()).tobytes()
        self.assertEqual(a, empty)
