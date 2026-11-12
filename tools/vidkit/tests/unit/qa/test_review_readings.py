import unittest

from vidkit.qa import ReviewProfile, SubtitleLine
from vidkit.qa.impl.cue_report import cue_problems
from vidkit.qa.impl.motion import cuts, flash_windows, motion_per_second, still_run

P = ReviewProfile()


class TestCuts(unittest.TestCase):
    def test_a_jump_after_three_quiet_frames_is_a_cut_and_a_crossfade_is_not(self):
        """VK-26 (MO-8): a luma change of 40 after quiet frames at 10 fps is a cut at 0.4 s; a ramp of changes (a cross-fade) and a change too early to have three
        quiet frames before it are not."""
        self.assertEqual(cuts([0, 0, 0, 0, 40, 0, 0, 0, 0, 0], 10.0, P), [0.4])
        self.assertEqual(cuts([0, 0, 0, 12, 30, 30, 12, 0], 10.0, P), [])      # the quiet frames before it moved more than the limit
        self.assertEqual(cuts([0, 40, 0, 0, 0], 10.0, P), [])                 # frame 1 has no three frames before it

    def test_the_jump_limit_is_inclusive_and_comes_from_the_profile(self):
        """VK-26 (MO-8): exactly the limit counts; a profile with a higher limit finds nothing."""
        series = [0, 0, 0, 25.0, 0]
        self.assertEqual(len(cuts(series, 10.0, P)), 1)
        self.assertEqual(cuts(series, 10.0, ReviewProfile(cut_jump=26.0)), [])


class TestMotion(unittest.TestCase):
    def test_motion_per_second_averages_whole_seconds_only(self):
        """VK-26 (MO-9): at 2 fps two seconds of four frames give two means; a trailing part of a second is left out."""
        self.assertEqual(motion_per_second([1.0, 3.0, 0.0, 0.0, 9.0], 2.0), [2.0, 0.0])

    def test_the_longest_still_run_is_found_with_its_start_and_a_tie_keeps_the_first(self):
        """VK-26 (MO-10): the run of seconds under the limit that is longest is reported as (start, length); equal runs report the earlier; no run is (0, 0)."""
        self.assertEqual(still_run([1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0], P), (4, 3))
        self.assertEqual(still_run([0.0, 0.0, 1.0, 0.0, 0.0], P), (0, 2))
        self.assertEqual(still_run([1.0, 2.0], P), (0, 0))

    def test_the_still_limit_is_exclusive_and_comes_from_the_profile(self):
        """VK-26 (MO-10): a second with exactly `static_motion` change is not still."""
        self.assertEqual(still_run([P.static_motion, P.static_motion], P), (0, 0))
        self.assertEqual(still_run([0.2, 0.2], ReviewProfile(static_motion=0.5)), (0, 2))


class TestFlash(unittest.TestCase):
    def test_opposite_swings_in_one_second_are_reported_and_a_slow_change_is_not(self):
        """VK-26 (VI-3): a frame series alternating black and white at 8 fps is flagged; a series that rises slowly has no swing at all."""
        swings, bad = flash_windows([0, 255] * 4, 8.0, ReviewProfile(flash_flips=3))
        self.assertEqual(swings, 7)
        self.assertTrue(bad)
        self.assertEqual(flash_windows([i * 2 for i in range(100)], 30.0, P), (0, []))

    def test_one_big_swing_alone_is_counted_but_not_reported(self):
        """VK-26 (VI-3): a single cut to a bright frame is a swing, not a flash."""
        self.assertEqual(flash_windows([10, 10, 200, 200, 200], 10.0, P), (1, []))


class TestCueReport(unittest.TestCase):
    def test_each_limit_names_the_cue_that_breaks_it(self):
        """VK-26 (TX-1 to TX-3): too fast (22 characters in 1 s), a line over 42 characters, three lines, under 0.8 s (only cue 4) and an overlap each name their cue number."""
        cues = [SubtitleLine(0.0, 1.0, ("a" * 22,)),                      # 1: 22 cps
                SubtitleLine(2.0, 6.0, ("b" * 43,)),                      # 2: a long line (10.8 cps)
                SubtitleLine(7.0, 11.0, ("c", "d", "e")),                 # 3: three lines
                SubtitleLine(12.0, 12.5, ("f",)),                         # 4: 0.5 s
                SubtitleLine(12.3, 15.0, ("g",))]                         # 5: starts before 4 ends
        bad = cue_problems(cues, P)
        self.assertEqual(bad["fast"], [(1, 22.0)])
        self.assertEqual((bad["long"], bad["many"], bad["short"], bad["overlap"]), ([2], [3], [4], [5]))

    def test_limits_are_inclusive_and_come_from_the_profile(self):
        """VK-26 (TX-1 to TX-3): exactly 20 cps, 42 characters, 2 lines and 0.8 s are all allowed; a stricter profile reports them."""
        cue = SubtitleLine(0.0, 0.8, ("x" * 16,))                         # 20 cps, 0.8 s
        edge = [SubtitleLine(0.0, 3.0, ("y" * 42, "z"))]
        self.assertEqual(sum(len(v) for v in cue_problems([cue], P).values()), 0)
        self.assertEqual(sum(len(v) for v in cue_problems(edge, P).values()), 0)
        self.assertEqual(cue_problems(edge, ReviewProfile(max_line_chars=41))["long"], [1])

    def test_touching_cues_do_not_overlap_but_a_millisecond_into_the_next_does_not_either(self):
        """VK-26 (TX-3): a cue that starts exactly when the one before ends, or within a millisecond before it, is not an overlap."""
        cues = [SubtitleLine(0.0, 2.0, ("a",)), SubtitleLine(2.0, 4.0, ("b",)), SubtitleLine(3.9995, 6.0, ("c",))]
        self.assertEqual(cue_problems(cues, P)["overlap"], [])
