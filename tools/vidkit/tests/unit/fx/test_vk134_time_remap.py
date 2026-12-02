"""Unit tests for the time maps of a footage layer (VK-134, D-199 section 3.7)."""
import unittest

from vidkit.core import VidkitError
from vidkit.fx import FreezeRemap, PointRemap, ReverseRemap, SpeedRemap, TimeMapPoint


class TestVk134TimeRemap(unittest.TestCase):
    def test_vk134_speed_and_freeze_map_layer_time_to_clip_time(self):
        """VK-134: speed 2 doubles the clip second; freeze holds the clip second reached at the freeze time."""
        self.assertEqual(SpeedRemap(2.0).source_time(1.5), 3.0)
        f = FreezeRemap(1.0, 1.5)
        self.assertEqual((f.source_time(0.5), f.source_time(1.0), f.source_time(9.0)), (0.75, 1.5, 1.5))
        self.assertEqual(f.max_source(9.0), 1.5)

    def test_vk134_reverse_runs_the_opened_stretch_backwards_and_never_below_zero(self):
        """VK-134: a 3 s layer reversed shows clip second 3 at the start and 0 at the end."""
        r = ReverseRemap(3.0)
        self.assertEqual((r.source_time(0.0), r.source_time(1.0), r.source_time(3.0), r.source_time(9.0)), (3.0, 2.0, 0.0, 0.0))
        self.assertEqual(r.max_source(3.0), 3.0)

    def test_vk134_points_interpolate_hold_before_and_continue_after(self):
        """VK-134: between anchors the map is straight; before the first it holds; after the last it keeps the last speed."""
        m = PointRemap([TimeMapPoint(1.0, 0.0), TimeMapPoint(3.0, 1.0), TimeMapPoint(4.0, 3.0)])
        self.assertEqual((m.source_time(0.0), m.source_time(2.0), m.source_time(3.5), m.source_time(5.0)), (0.0, 0.5, 2.0, 5.0))

    def test_vk134_a_time_map_that_goes_backwards_names_the_fix(self):
        """VK-134: non-increasing layer seconds or decreasing clip seconds are refused and point to `reverse`."""
        for pts in ([(0, 0), (0, 1)], [(0, 2), (1, 1)]):
            with self.assertRaises(VidkitError) as cm:
                PointRemap([TimeMapPoint(*p) for p in pts])
            self.assertIn("reverse", cm.exception.fix)
        with self.assertRaises(VidkitError):
            PointRemap([TimeMapPoint(0, 0)])
        with self.assertRaises(VidkitError):
            TimeMapPoint(-1.0, 0.0)
        with self.assertRaises(VidkitError):
            FreezeRemap(-0.1)


if __name__ == "__main__":
    unittest.main()
