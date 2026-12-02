"""VK-143 (D-200): a layer that holds a place after its track was lost is reported."""
import unittest

from vidkit.core import Composition, Span
from vidkit.project.impl.track_motion import TrackMotion
from vidkit.qa import TrackLostRule
from vidkit.scene import AnimatedLayer, ComposedMotion, KeyframeLayerMotion, LayeredScene, NullLayer


def _scene(motion, span=Span(0.0, 2.0)):
    return LayeredScene("SC-1", Composition(4, 4, 10, 2.0), (AnimatedLayer(NullLayer(span), motion),))


def _track(lost):
    return TrackMotion("car", ((0.0, 0.0, 0.0), (2.0, 20.0, 0.0)), tuple(lost), 1.0, 0.0)


class TestVk143TrackLost(unittest.TestCase):
    def test_vk143_a_lost_track_inside_the_span_is_reported_with_its_second(self):
        """VK-143: the path is lost at 0.8 s and the layer lasts to 2 s, so one finding at 0.8 s."""
        found = TrackLostRule().check(_scene(_track([0.8])))
        self.assertEqual([(f.code, round(f.second, 2)) for f in found], [("LINT-TRACK-LOST", 0.8)])

    def test_vk143_a_track_that_is_never_lost_is_not_reported(self):
        """VK-143: no lost second, no finding."""
        self.assertEqual(TrackLostRule().check(_scene(_track([]))), [])

    def test_vk143_a_track_lost_after_the_layer_ends_is_not_reported(self):
        """VK-143: the path is lost at 1.5 s but the layer ends at 1.0 s."""
        self.assertEqual(TrackLostRule().check(_scene(_track([1.5]), Span(0.0, 1.0))), [])

    def test_vk143_a_track_inside_a_composed_motion_is_found(self):
        """VK-143: `keys` plus `track` on one layer is a composed motion; the lost track is still seen."""
        keys = KeyframeLayerMotion(((0.0, 0.0, 0.0, 1.0, 1.0, 0.0),))
        self.assertEqual(len(TrackLostRule().check(_scene(ComposedMotion([keys, _track([0.8])])))), 1)


if __name__ == "__main__":
    unittest.main()
