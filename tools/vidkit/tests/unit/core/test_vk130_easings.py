"""Unit tests for the named easing curves and their resolver (VK-130, D-199 section 3.3)."""
import unittest

from vidkit.core import CubicBezierEasing, StandardEasingResolver, VidkitError
from vidkit.scene import KeyframeLayerMotion
from vidkit.core import Span

R = StandardEasingResolver()


class TestVk130Easings(unittest.TestCase):
    def test_vk130_every_catalogue_curve_starts_at_zero_and_ends_at_one(self):
        """VK-130: each named curve returns 0 at the start and 1 at the end."""
        for name in R.names():
            with self.subTest(name):
                curve = R.resolve(name)
                self.assertAlmostEqual(curve.value(0.0), 0.0, places=6)
                self.assertAlmostEqual(curve.value(1.0), 1.0, places=6)

    def test_vk130_power_curves_match_their_formula(self):
        """VK-130: in_cubic is u cubed, out_quad is 1-(1-u)^2."""
        self.assertAlmostEqual(R.resolve("in_cubic").value(0.5), 0.125)
        self.assertAlmostEqual(R.resolve("out_quad").value(0.5), 0.75)

    def test_vk130_bezier_matches_the_known_css_ease_value(self):
        """VK-130: cubic-bezier(0.25, 0.1, 0.25, 1) is about 0.802 at the middle."""
        self.assertAlmostEqual(CubicBezierEasing(0.25, 0.1, 0.25, 1.0).value(0.5), 0.8024, places=3)
        self.assertAlmostEqual(R.resolve("bezier(0.25, 0.1, 0.25, 1)").value(0.5), 0.8024, places=3)

    def test_vk130_back_overshoots_and_hold_steps(self):
        """VK-130: out_back goes past 1 before settling; hold stays at 0 until the end."""
        self.assertGreater(max(R.resolve("out_back").value(i / 100) for i in range(101)), 1.05)
        self.assertEqual(R.resolve("hold").value(0.99), 0.0)

    def test_vk130_alias_from_the_pack_resolves_to_its_curve(self):
        """VK-130: a pack name maps to a catalogue name or a bezier."""
        r = StandardEasingResolver({"settle": "out_back", "snap": "bezier(0.2,0,0,1)"})
        self.assertGreater(r.resolve("settle").value(0.6), 1.0)
        self.assertIn("snap", r.names())

    def test_vk130_unknown_name_suggests_the_nearest_with_a_fix(self):
        """VK-130: a typo gets a did-you-mean fix and the pointer."""
        with self.assertRaises(VidkitError) as cm:
            R.resolve("in_cubc", "SC-1/layers/0/keys/1/ease")
        self.assertIn("SC-1/layers/0/keys/1/ease", str(cm.exception))
        self.assertIn("in_cubic", str(cm.exception.fix))

    def test_vk130_bezier_with_x_outside_zero_one_is_refused_with_a_fix(self):
        """VK-130: x values outside 0..1 would run time backwards."""
        with self.assertRaises(VidkitError) as cm:
            R.resolve("bezier(2,0,0,1)")
        self.assertIn("between 0 and 1", str(cm.exception.fix))

    def test_vk130_keyframes_use_the_curve_of_each_segment_and_default_when_none(self):
        """VK-130: with `hold` the value stays at the first key until the next; with no curve the old ease-out is kept."""
        keys = ((0.0, 0.0, 0.0, 1.0, 1.0, 0.0), (1.0, 100.0, 0.0, 1.0, 1.0, 0.0))
        span = Span(0.0, 1.0)
        held = KeyframeLayerMotion(keys, (R.resolve("hold"), None)).sample(0.5, span)[0]
        default = KeyframeLayerMotion(keys).sample(0.5, span)[0]
        self.assertEqual(held, 0.0)
        self.assertAlmostEqual(default, 87.5)


if __name__ == "__main__":
    unittest.main()
