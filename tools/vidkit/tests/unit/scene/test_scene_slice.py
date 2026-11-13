import unittest

from vidkit.core import Composition
from vidkit.scene import Join, PlacedLayer, Scene, SceneError, SceneSlice, SequentialScene, Slot

from tests.fakes.doubles import FakeLayer


class Ticks(Scene):
    """A scene whose `frame(t)` returns `t`, so a test can see which second a slice asked for."""

    def __init__(self, name="A", seconds=3.0, fps=10):
        self._name, self._composition = name, Composition(4, 4, fps, seconds)
        self.layer = FakeLayer()

    name = property(lambda self: self._name)
    composition = property(lambda self: self._composition)
    layers = property(lambda self: (self.layer,))

    def placed_layers(self):
        return (PlacedLayer(self.layer, 12, self._name),)

    def frame(self, t, ctx):
        return t


class TestSceneSlice(unittest.TestCase):
    def test_a_slice_draws_the_frames_of_the_whole_scene_from_zero(self):
        """VK-59: frame 0 of a slice that starts at frame 12 is the frame the whole scene draws at 1.2 s; the slice is as long as asked and keeps size and rate."""
        part = SceneSlice(Ticks(), 12, 8, "A part")
        self.assertAlmostEqual(part.frame(0.0, None), 1.2)
        self.assertAlmostEqual(part.frame(0.5, None), 1.7)
        self.assertEqual((part.name, part.composition.frames, part.composition.fps, part.composition.size), ("A part", 8, 10, (4, 4)))

    def test_a_slice_moves_the_places_of_the_layers_with_it(self):
        """VK-59: a layer placed at frame 12 of the scene is at frame 2 of a slice that starts at 10, so a check that reads the places still sees the right frames."""
        placed = SceneSlice(Ticks(), 10, 10).placed_layers()
        self.assertEqual([(p.offset, p.scene_name) for p in placed], [(2, "A")])

    def test_a_slice_outside_the_scene_or_without_frames_is_refused(self):
        """VK-59: a slice that begins before frame 0, has no frame or runs past the end is a SceneError that names the scene."""
        for first, frames in ((-1, 5), (0, 0), (25, 6), (31, 1)):
            with self.subTest((first, frames)), self.assertRaises(SceneError) as cm:
                SceneSlice(Ticks(), first, frames)
            self.assertIn("A", str(cm.exception))

    def test_a_sequence_tells_where_each_scene_starts_and_what_it_is_called(self):
        """VK-59: `slots` and `scene_names` of a sequence give each scene's first frame and length in order, which is what `video-scene` cuts by."""
        seq = SequentialScene("S", Composition(4, 4, 10, 0.5), [Ticks("SC-1", 0.2), Ticks("SC-2", 0.3)], [Slot(0, 2), Slot(2, 3)], [Join(0)], None)
        self.assertEqual(seq.scene_names, ("SC-1", "SC-2"))
        self.assertEqual([(s.start, s.frames) for s in seq.slots], [(0, 2), (2, 3)])


if __name__ == "__main__":
    unittest.main()
