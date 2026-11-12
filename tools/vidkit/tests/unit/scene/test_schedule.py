import unittest

from vidkit.scene import CumulativeBoundary, Join, PerSceneRounding, SceneError, Slot

from tests.fakes.doubles import FakeLayer


class SchedulerContract:
    """VK-47: every scheduler gives contiguous slots from 0 and refuses bad boundaries."""

    def make(self):
        raise NotImplementedError

    def test_slots_are_contiguous_and_start_at_zero(self):
        """VK-10, VK-03: slots follow each other with no gap and the first starts at frame 0."""
        slots = self.make().schedule([0.0, 1.1, 2.5, 4.0], 30)
        self.assertEqual(slots[0].start, 0)
        for a, b in zip(slots, slots[1:]):
            self.assertEqual(b.start, a.start + a.frames)
        self.assertTrue(all(s.frames >= 1 for s in slots))

    def test_scheduler_rejects_non_increasing_boundaries_and_sub_frame_scenes(self):
        """VK-10: a boundary list that does not start at 0, does not increase, or leaves a scene under one frame is a SceneError."""
        for bad in ([0.0], [1.0, 2.0], [0.0, 2.0, 2.0], [0.0, 2.0, 1.0], [0.0, 0.01, 1.0]):
            with self.subTest(bad), self.assertRaises(SceneError):
                self.make().schedule(bad, 30)
        with self.assertRaises(SceneError) as cm:
            self.make().schedule([0.0, 0.01, 1.0], 30)
        self.assertIn("shorter than one frame", str(cm.exception))


class TestPerSceneRounding(SchedulerContract, unittest.TestCase):
    make = lambda self: PerSceneRounding()

    def test_per_scene_rounding_reproduces_the_old_run_lengths(self):
        """VK-10, VK-30: each length is round(duration x fps) as the old `run` did; Python rounds ties to even (3.5 gives 4, 2.5 gives 2)."""
        slots = PerSceneRounding().schedule([0.0, 0.625, 1.5, 2.375], 4)   # 2.5, 3.5, 3.5 frames, exact in binary
        self.assertEqual([s.frames for s in slots], [2, 4, 4])


class TestCumulativeBoundary(SchedulerContract, unittest.TestCase):
    make = lambda self: CumulativeBoundary()

    def test_cumulative_boundary_sums_exactly_to_the_rounded_last_boundary(self):
        """VK-10, VK-03: the total length is round(last boundary x fps), whatever the scene lengths."""
        b = [0.0] + [3.4 / 30 * k for k in range(1, 11)]
        self.assertEqual(sum(s.frames for s in CumulativeBoundary().schedule(b, 30)), round(b[-1] * 30))

    def test_cumulative_boundary_has_no_drift_where_per_scene_rounding_has(self):
        """VK-10: ten scenes of 3.4 frames are 34 frames in all; per-scene rounding gives 30 (it loses 0.4 frame per scene), the cumulative one gives 34."""
        b = [0.0] + [3.4 / 30 * k for k in range(1, 11)]
        self.assertEqual(sum(s.frames for s in PerSceneRounding().schedule(b, 30)), 30)
        self.assertEqual(sum(s.frames for s in CumulativeBoundary().schedule(b, 30)), 34)


class TestSlotAndJoin(unittest.TestCase):
    def test_slot_and_join_reject_unusable_values(self):
        """VK-10: a slot needs start >= 0 and one frame; a join with overlap needs a transition; a hard cut needs none."""
        for bad in ((-1, 5), (0, 0)):
            with self.assertRaises(SceneError):
                Slot(*bad)
        with self.assertRaises(SceneError):
            Join(2)
        with self.assertRaises(SceneError):
            Join(-1)
        self.assertEqual(Join(0).frames, 0)


class TestLayerSpan(unittest.TestCase):
    def test_layer_active_is_half_open_at_start_and_end(self):
        """VK-01: a layer is active from its start and no longer at its end."""
        layer = FakeLayer((1.0, 2.0))
        self.assertEqual([layer.active(t) for t in (0.99, 1.0, 1.99, 2.0)], [False, True, True, False])
