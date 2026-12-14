"""Unit tests for the reader of `timeline.json` (VK-162, EPIC-041B)."""
import unittest

from tests.fakes.timeline import FakeKeyCatalogue, parse, timeline, video
from vidkit.timeline import EditFrame, EditTime, TimelineError


class TestVk162Values(unittest.TestCase):
    def test_vk162_time_is_seconds_or_a_reference_not_both(self):
        """VK-162, VK-163: EditTime holds seconds or a clip reference."""
        self.assertEqual(EditTime(seconds=1.5).seconds, 1.5)
        for bad in ({}, {"seconds": 1.0, "clip": "A"}, {"clip": "A", "edge": "middle"}):
            with self.assertRaises(TimelineError):
                EditTime(**bad)
        with self.assertRaises(TimelineError) as ctx:
            EditTime(seconds=-0.1)
        self.assertEqual(ctx.exception.code, "TL-09")

    def test_vk162_frame_invariants(self):
        """VK-162, VK-164: a box is inside the picture, zoom is 1 or more, a box and a focus do not mix."""
        for bad in ({"box": (0.5, 0.0, 0.4, 1.0)}, {"box": (0.0, 0.0, 1.2, 1.0)}, {"zoom": 0.9}, {"box": (0, 0, 1, 1), "focus": "a"}, {"anchor": "middle"}):
            with self.assertRaises(TimelineError, msg=bad) as ctx:
                EditFrame(**bad)
            self.assertEqual(ctx.exception.code, "TL-07")

    def test_vk162_frame_inherit_takes_missing_keys_from_frame(self):
        """VK-164: `move` writes only what changes; a written box or focus replaces both of the frame."""
        frame = EditFrame(focus="gemma", zoom=1.0, anchor="left")
        self.assertEqual(EditFrame(zoom=1.4).inherit(frame), EditFrame(None, "gemma", 1.4, "left"))
        self.assertEqual(EditFrame(box=(0, 0, 0.5, 0.5)).inherit(frame), EditFrame((0, 0, 0.5, 0.5), None, 1.0, "left"))


class TestVk162Parse(unittest.TestCase):
    def fail_pointer(self, data, keys=None):
        with self.assertRaises(TimelineError) as ctx:
            parse(data, keys)
        return ctx.exception

    def test_vk162_reads_references_and_defaults(self):
        """VK-162: after / with / plus and seconds become EditTime values."""
        data = timeline([video("V1", duration=2)], voice=("voice", [{"id": "T1", "audio": "a.mp3", "start": {"after": "V1", "plus": -0.5}},
                                                                    {"id": "T2", "audio": "b.mp3", "start": {"with": "T1"}}]))
        t = parse(data)
        t1, t2 = t.tracks[1].clips
        self.assertEqual((t1.start.clip, t1.start.edge, t1.start.plus), ("V1", "end", -0.5))
        self.assertEqual((t2.start.clip, t2.start.edge, t2.start.plus), ("T1", "start", 0.0))

    def test_vk162_unknown_key_names_pointer_and_near_match(self):
        """VK-162: an unknown key reports its JSON pointer and the nearest key."""
        err = self.fail_pointer(timeline([video("V1", duration=2, durration=3)]))
        self.assertEqual(err.pointer, "/tracks/0/clips/0/durration")
        self.assertIn("duration", str(err))
        self.assertEqual(self.fail_pointer({"schema": "timeline/1", "track": []}).pointer, "/track")

    def test_vk162_layer_keys_ask_the_key_catalogue(self):
        """VK-162: a key of a layer that its effect does not know is reported with the pointer inside `layer`."""
        keys = FakeKeyCatalogue({"FX-22": ("fx", "name", "span")})
        ok = timeline([video("V1", duration=1, layer={"fx": "FX-22", "name": "x"})])
        parse(ok, keys)
        err = self.fail_pointer(timeline([video("V1", duration=1, layer={"fx": "FX-22", "nme": "x"})]), keys)
        self.assertEqual(err.pointer, "/tracks/0/clips/0/layer/nme")

    def test_regression_unknown_layer_key_fix_names_a_command_that_exists(self):
        """Review of 2026-12-14: the fix of an unknown layer key sent the author to `video-keys`, a command that does not exist; it names `video-describe`, which prints the key catalogue."""
        keys = FakeKeyCatalogue({"FX-22": ("fx", "name", "span")})
        err = self.fail_pointer(timeline([video("V1", duration=1, layer={"fx": "FX-22", "nme": "x"})]), keys)
        self.assertIn("video-describe", err.fix)
        self.assertNotIn("video-keys", err.fix)

    def test_vk162_wrong_types_and_values(self):
        """VK-162: a string where a number belongs, a negative second, a bad schema are errors with a pointer."""
        self.assertEqual(self.fail_pointer(timeline([video("V1", duration="2")])).pointer, "/tracks/0/clips/0/duration")
        self.assertEqual(self.fail_pointer(timeline([video("V1", start=-1, duration=2)])).code, "TL-09")
        self.assertEqual(self.fail_pointer({"schema": "timeline/2", "tracks": []}).pointer, "/schema")
        self.assertEqual(self.fail_pointer(timeline([video("V1", duration=2, frame={"zoom": 0.5}, picture="P")])).code, "TL-07")

    def test_vk162_required_keys_by_track_kind(self):
        """VK-162, VK-165 TL-11: a clip lacks a key its track needs, or has both `picture` and `layer`."""
        cases = [
            timeline([{"id": "V1", "duration": 1}]),
            timeline([video("V1", picture="P", layer={"fx": "FX-22"}, duration=1)]),
            timeline([video("V1", duration=1)], voice=("voice", [{"id": "T1", "start": 0}])),
            timeline([video("V1", duration=1)], over=("overlay", [{"id": "O1", "start": 0, "end": 1}])),
            timeline([video("V1", duration=1)], voice=("voice", [{"id": "T1", "audio": "a", "start": 0, "layer": {"fx": "FX-22"}}])),
        ]
        for data in cases:
            self.assertEqual(self.fail_pointer(data).code, "TL-11", data)

    def test_vk162_a_bed_without_end_or_duration_is_tl12(self):
        """VK-162, VK-165 TL-12: a bed can loop, so it must say how long it runs."""
        data = timeline([video("V1", duration=1)], music=("bgm", [{"id": "M1", "sound": "B", "start": 0}]))
        self.assertEqual(self.fail_pointer(data).code, "TL-12")

    def test_vk162_one_video_track_and_one_voice_track(self):
        """VK-162, VK-165 TL-11: more than one `video` or `voice` track is an error."""
        two_video = timeline([video("V1", duration=1)], more=("video", [video("V2", duration=1)]))
        self.assertEqual(self.fail_pointer(two_video).code, "TL-11")
        v = ("voice", [{"id": "T1", "audio": "a", "start": 0}])
        self.assertEqual(self.fail_pointer(timeline([video("V1", duration=1)], one=v, two=("voice", [{"id": "T2", "audio": "b", "start": 0}]))).code, "TL-11")

    def test_vk162_duplicate_id_and_end_with_duration(self):
        """VK-162: an id is used once; a clip has `end` or `duration`, not both."""
        self.assertEqual(self.fail_pointer(timeline([video("A", duration=1), video("A", duration=1)])).code, "TL-05")
        self.assertEqual(self.fail_pointer(timeline([video("A", duration=1, end=2)])).code, "TL-11")

    def test_vk162_transition_forms(self):
        """VK-162: a transition is a pack name or {fx, seconds}; zero seconds is TL-13."""
        t = parse(timeline([video("A", duration=2), video("B", duration=2, transition="dissolve"), video("C", duration=2, transition={"fx": "FX-11", "seconds": 0.3})]))
        self.assertEqual([c.transition for c in t.tracks[0].clips], [None, "dissolve", ("FX-11", 0.3)])
        self.assertEqual(self.fail_pointer(timeline([video("A", duration=2, transition={"fx": "FX-11", "seconds": 0})])).code, "TL-13")
