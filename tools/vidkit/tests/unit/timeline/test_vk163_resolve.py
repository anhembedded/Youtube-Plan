"""Unit tests for the seconds of every clip (VK-163, D-212, EPIC-041B)."""
import unittest

from tests.fakes.timeline import parse, timeline, video
from vidkit.timeline import GraphEditResolver, TimelineError


def placed(data, lengths=None):
    return {p.clip: (p.start, p.end) for p in GraphEditResolver().resolve(parse(data), lengths or {})}


class TestVk163Resolve(unittest.TestCase):
    def test_vk163_after_and_with_resolve_from_measured_lengths(self):
        """VK-163: `after` is the end of a clip, `with` its start, `plus` shifts; a line takes the measured length of its file."""
        voice = [{"id": "T1", "audio": "a.mp3", "start": 0.3}, {"id": "T2", "audio": "b.mp3", "start": {"after": "T1", "plus": 0.6}},
                 {"id": "T3", "audio": "c.mp3", "start": {"with": "T2", "plus": 0.1}}]
        p = placed(timeline([video("V1", start=0, end={"after": "T2", "plus": 0.4})], voice=("voice", voice)), {"T1": 2.0, "T2": 1.5, "T3": 1.0})
        self.assertEqual(p["T1"], (0.3, 2.3))
        self.assertAlmostEqual(p["T2"][0], 2.9)
        self.assertAlmostEqual(p["T2"][1], 4.4)
        self.assertAlmostEqual(p["T3"][0], 3.0)
        self.assertAlmostEqual(p["V1"][1], 4.8)

    def test_vk163_video_clips_join_without_start(self):
        """VK-163: a `video` clip without `start` follows the clip before it; the first starts at 0."""
        p = placed(timeline([video("A", duration=2), video("B", duration=1.5), video("C", duration=1)]))
        self.assertEqual((p["A"], p["B"], p["C"]), ((0.0, 2.0), (2.0, 3.5), (3.5, 4.5)))

    def test_vk163_video_length_is_the_video_track_only(self):
        """VK-163: music and effects never stretch the video; `duration: "end"` runs to the end of the video track."""
        music = ("bgm", [{"id": "M1", "sound": "BGM-01", "start": 0, "duration": "end"}])
        sfx = ("sfx", [{"id": "S1", "sound": "SFX-01", "start": {"with": "B"}}, {"id": "S2", "sound": "SFX-02", "start": 5}])
        p = placed(timeline([video("A", duration=2), video("B", duration=1)], m=music, s=sfx), {"S1": 9.0, "S2": 30.0})
        self.assertEqual(p["M1"], (0.0, 3.0))
        self.assertEqual(p["S1"], (2.0, 11.0))

    def test_vk163_a_clip_can_follow_a_later_track_without_order(self):
        """VK-163: references resolve whatever the order of tracks and clips."""
        voice = ("voice", [{"id": "T1", "audio": "a", "start": {"after": "V1"}}])
        p = placed(timeline([video("V1", duration=2), video("V2", end={"after": "T1"})], v=voice), {"T1": 1.0})
        self.assertEqual(p["V2"], (2.0, 3.0))

    def test_vk163_unknown_id_is_tl05_with_a_hint(self):
        """VK-163, TL-05: a reference to a clip that does not exist names the nearest id."""
        data = timeline([video("V1", duration=2)], voice=("voice", [{"id": "T01", "audio": "a", "start": {"after": "T10"}}, {"id": "T10", "audio": "b", "start": 5}]))
        data["tracks"][1]["clips"][0]["start"] = {"after": "T1O"}
        with self.assertRaises(TimelineError) as ctx:
            placed(data, {"T01": 1, "T10": 1})
        self.assertEqual(ctx.exception.code, "TL-05")
        self.assertIn("T10", str(ctx.exception))
        self.assertEqual(ctx.exception.pointer, "/tracks/1/clips/0/start")

    def test_vk163_cycle_names_the_chain(self):
        """VK-163, TL-05: clips that depend on each other are reported with the chain of ids."""
        voice = [{"id": "A", "audio": "a", "start": {"after": "B"}}, {"id": "B", "audio": "b", "start": {"after": "A"}}]
        with self.assertRaises(TimelineError) as ctx:
            placed(timeline([video("V1", duration=2)], v=("voice", voice)), {"A": 1, "B": 1})
        self.assertEqual(ctx.exception.code, "TL-05")
        self.assertIn("A.", str(ctx.exception))
        self.assertIn("B.", str(ctx.exception))

    def test_vk163_a_clip_that_waits_for_its_own_end_is_a_cycle(self):
        """VK-163, TL-05: a last video clip that runs to the end of the video waits for itself."""
        with self.assertRaises(TimelineError) as ctx:
            placed(timeline([video("V1", duration="end")]))
        self.assertEqual(ctx.exception.code, "TL-05")

    def test_vk163_negative_seconds_are_tl09(self):
        """VK-163, TL-09: a `plus` that pushes a start below 0, or an end before its start."""
        voice = ("voice", [{"id": "T1", "audio": "a", "start": {"with": "V1", "plus": -1.0}}])
        with self.assertRaises(TimelineError) as ctx:
            placed(timeline([video("V1", duration=2)], v=voice), {"T1": 1})
        self.assertEqual(ctx.exception.code, "TL-09")
        with self.assertRaises(TimelineError) as ctx:
            placed(timeline([video("V1", start=3, end=2)]))
        self.assertEqual(ctx.exception.code, "TL-09")

    def test_vk163_an_audio_clip_without_a_measured_length_asks_for_one(self):
        """VK-163: no `end`, no `duration` and no measured length cannot be placed."""
        with self.assertRaises(TimelineError) as ctx:
            placed(timeline([video("V1", duration=2)], v=("voice", [{"id": "T1", "audio": "a", "start": 0}])))
        self.assertIn("T1", str(ctx.exception))

    def test_vk163_long_chains_do_not_recurse(self):
        """VK-163: 2000 clips each following the one before resolve without a recursion error."""
        data = timeline([video(f"V{i}", duration=0.5) for i in range(2000)])
        self.assertEqual(placed(data)["V1999"], (999.5, 1000.0))
