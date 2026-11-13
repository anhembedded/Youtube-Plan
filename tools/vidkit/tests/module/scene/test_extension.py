import unittest

from tests.contracts import check_samples
from tests.fakes.doubles import FlatLayer, make_ctx
from vidkit.core import Composition, DictRegistry
from vidkit.scene import Join, LayeredScene, Layer, Scene, SceneSlice, SequentialScene, Slot

SIZE = (6, 6)


class TintLayer(Layer):
    """A layer that exists only in this test: nothing in `scene` knows it (VK-14)."""
    kind, source, text = "image", "test", ""
    span = (0.0, 100.0)

    def __init__(self, grey=0):
        self._grey = grey

    def draw(self, canvas, t, ctx):
        FlatLayer((self._grey,) * 3).draw(canvas, t, ctx)


class TestNewLayerWithoutEditingScene(unittest.TestCase):
    def test_a_new_layer_can_be_added_without_editing_scene(self):
        """VK-14: a layer class defined outside `scene`, registered by name with its samples, builds into a scene and draws; no line of `scene` changes."""
        layers = DictRegistry()
        layers.register("tint", TintLayer, samples=((10,), (200,)))
        self.assertEqual(layers.names(), ["tint"])
        for args in layers.samples("tint"):
            scene = LayeredScene("T", Composition(*SIZE, 10, 0.3), (layers.get("tint")(*args),))
            self.assertEqual(scene.frame(0.0, make_ctx()).getpixel((0, 0))[0], args[0])


def layered():
    return LayeredScene("L", Composition(*SIZE, 10, 1.0), (FlatLayer(),))


def sequence():
    a = LayeredScene("A", Composition(*SIZE, 10, 0.5), (FlatLayer(),))
    return SequentialScene("Q", Composition(*SIZE, 10, 1.0), [a, a], [Slot(0, 5), Slot(5, 5)], [Join(0)], None)


def sliced():
    return SceneSlice(sequence(), 2, 6, "Q part")


class TestEverySceneKeepsTheContract(unittest.TestCase):
    SAMPLES = {LayeredScene: layered, SequentialScene: sequence, SceneSlice: sliced}

    def test_every_scene_satisfies_the_contract(self):
        """VK-47, VK-01: each scene gives an opaque frame of its composition's size, the same pixels whatever was asked before, and reports its
        layers through `placed_layers`."""
        for cls, scene in check_samples(self, Scene, self.SAMPLES):
            with self.subTest(cls.__name__):
                ctx = make_ctx()
                first = scene.frame(0.3, ctx)
                self.assertEqual(first.size, scene.composition.size)
                self.assertTrue(all(first.getpixel((x, y))[3] == 255 for x in range(6) for y in range(6)))
                scene.frame(0.9, ctx)
                self.assertEqual(scene.frame(0.3, ctx).tobytes(), first.tobytes())
                self.assertTrue(len(scene.placed_layers()) >= 1)
