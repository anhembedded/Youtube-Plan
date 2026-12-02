"""Unit tests for the seconds `video-frame` draws (D-191 3.1, VK-106)."""
from __future__ import annotations

import unittest
from types import SimpleNamespace as NS

from vidkit.core import VidkitError
from vidkit.project.impl.frame_times import check_selection, join_seconds, label_for, range_seconds, scene_at, scene_seconds

# three scenes at 10 fps: A 0..1 s, B 1..3 s (a 4-frame transition into C), C 3..5 s; A to B is a hard cut
SCENE = NS(scene_names=("A", "B", "C"), slots=(NS(start=0, frames=10), NS(start=10, frames=20), NS(start=30, frames=20)), joins=(NS(frames=0), NS(frames=4)))
FPS, SECONDS = 10, 5.0


class TestFrameTimes(unittest.TestCase):
    def test_range_by_step_and_by_count(self):
        """VK-106: a stretch by step is half-open; by count it is that many frames evenly."""
        self.assertEqual(range_seconds(0, 10, 0.5, None), [i * 0.5 for i in range(20)])
        self.assertEqual(range_seconds(2, 4, None, 4), [2.0, 2.5, 3.0, 3.5])

    def test_range_needs_one_of_step_or_count_and_an_order(self):
        """VK-106: neither, both, a reversed stretch and a zero step are errors with a fix."""
        for args in [(0, 1, None, None), (0, 1, 0.1, 2), (2, 1, 0.1, None), (0, 1, 0, None)]:
            with self.assertRaises(VidkitError) as c:
                range_seconds(*args)
            self.assertTrue(c.exception.fix)

    def test_scene_default_is_start_middle_and_last_frame(self):
        """VK-106: first, middle, and `end - 1/fps` of the scene, also for the last scene (inside the video)."""
        self.assertEqual(scene_seconds(SCENE, ["A"], None, FPS, SECONDS), [0.0, 0.45, 0.9])
        self.assertEqual(scene_seconds(SCENE, ["b"], None, FPS, SECONDS), [1.0, 1.95, 2.9])
        last = scene_seconds(SCENE, ["C"], None, FPS, SECONDS)
        self.assertAlmostEqual(last[-1], 4.9)
        self.assertLess(last[-1], SECONDS)

    def test_scene_by_count_and_several_scenes(self):
        """VK-106: `--count N` gives N even frames per scene; several scenes follow each other."""
        got = scene_seconds(SCENE, ["A", "C"], 2, FPS, SECONDS)
        self.assertEqual(len(got), 4)
        self.assertEqual(got[0], 0.0)

    def test_an_empty_scene_without_layers_still_has_a_slot(self):
        """VK-106: scenes come from the slots, not from the layers, so a scene with no layer can be named."""
        self.assertEqual(scene_seconds(NS(scene_names=("E",), slots=(NS(start=0, frames=1),)), ["E"], None, FPS, 0.1), [0.0])

    def test_a_count_below_one_is_an_error_not_the_default(self):
        """VK-106: `--count 0` or a negative count is refused for scenes and joins too."""
        for count in (0, -2):
            with self.assertRaises(VidkitError):
                scene_seconds(SCENE, ["A"], count, FPS, SECONDS)
            with self.assertRaises(VidkitError):
                join_seconds(SCENE, "A", count, FPS, SECONDS)

    def test_join_frames_of_a_real_sequence_lie_in_the_overlap(self):
        """VK-106: on a real `SequentialScene` the frames of a join over a transition are the ones where the two scenes are mixed: the first is still the earlier scene, the later ones differ from both scenes alone."""
        from vidkit.core import Composition, PillowFrameBlender, SmoothStep
        from vidkit.scene import Crossfade, Join, LayeredScene, SequentialScene, Slot
        ease = SmoothStep()
        comp = Composition(4, 4, 10, 5.0)
        mk = lambda n: LayeredScene(n, Composition(4, 4, 10, 2.0), ())
        seq = SequentialScene("S", comp, [mk("A"), mk("B")], [Slot(0, 25), Slot(25, 25)], [Join(4, Crossfade(PillowFrameBlender()))], ease)
        got = join_seconds(seq, "A", 4, 10, 5.0)
        self.assertEqual([round(t, 3) for t in got], [2.5, 2.6, 2.7, 2.8])
        self.assertEqual({scene_at(seq, t, 10) for t in got}, {"B"})

    def test_unknown_scene_names_the_ones_there_are(self):
        """VK-106: an unknown scene is an error whose fix lists the scene names."""
        with self.assertRaises(VidkitError) as c:
            scene_seconds(SCENE, ["Z"], None, FPS, SECONDS)
        self.assertIn("A, B, C", c.exception.fix)

    def test_join_over_a_transition_covers_the_overlap(self):
        """VK-106: a join with overlap shows N frames evenly over the overlap (default 6)."""
        got = join_seconds(SCENE, "B", 2, FPS, SECONDS)
        self.assertEqual([round(t, 3) for t in got], [3.0, 3.2])
        self.assertEqual(len(join_seconds(SCENE, "B", None, FPS, SECONDS)), 6)

    def test_join_over_a_hard_cut_is_half_a_second_either_side(self):
        """VK-106: a hard cut shows the window from boundary - 0.5 s up to boundary + 0.5 s."""
        got = join_seconds(SCENE, "A", 4, FPS, SECONDS)
        self.assertEqual([round(t, 3) for t in got], [0.5, 0.75, 1.0, 1.25])

    def test_join_window_is_clamped_into_the_video(self):
        """VK-106: a boundary near the start clamps to 0 and duplicates drop out."""
        sc = NS(scene_names=("A", "B"), slots=(NS(start=0, frames=2), NS(start=2, frames=20)), joins=(NS(frames=0),))
        got = join_seconds(sc, "A", 6, FPS, 2.2)
        self.assertEqual(got[0], 0.0)
        self.assertEqual(len(got), len(set(got)))

    def test_join_after_the_last_scene_is_an_error_with_a_fix(self):
        """VK-106: the last scene has no join after it."""
        with self.assertRaises(VidkitError) as c:
            join_seconds(SCENE, "C", None, FPS, SECONDS)
        self.assertTrue(c.exception.fix)

    def test_scene_at_follows_the_slot_and_label_reads_second_and_scene(self):
        """VK-106: the scene of a second is the one whose slot holds its frame; a label is the second and the scene."""
        self.assertEqual(scene_at(SCENE, 0.95, FPS), "B")
        self.assertEqual(scene_at(SCENE, 4.9, FPS), "C")
        self.assertIsNone(scene_at(NS(), 1.0, FPS))
        self.assertEqual(label_for(12.5, "SC-3", 1), "12.5s SC-3")
        self.assertEqual(label_for(1.0, None, 1), "1.0s")


    def test_a_flag_the_chosen_selection_would_ignore_is_refused(self):
        """VK-106, TASK-024 (finding D-2 of EPIC-034): `--every` with `--scene` or `--join`, `--to` with `--at`, `--count` with `--at`, and two ways of picking seconds are errors with a fix; valid sets pass."""
        bad = [((), None, None, ("A",), None, 1.0, None), ((), None, None, (), "A", 0.5, None), ((1.0,), None, 9.0, (), None, None, None),
               ((1.0,), None, None, (), None, None, 3), ((1.0,), 0.0, 2.0, (), None, 1.0, None), ((), None, None, ("A",), "B", None, None)]
        for args in bad:
            with self.subTest(args=args), self.assertRaises(VidkitError) as caught:
                check_selection(*args)
            self.assertTrue(caught.exception.fix)
        for args in [((1.0, 2.0), None, None, (), None, None, None), ((), 0.0, 4.0, (), None, None, 3), ((), None, None, ("A",), None, None, 5), ((), None, None, (), "A", None, None)]:
            check_selection(*args)


if __name__ == "__main__":
    unittest.main()
