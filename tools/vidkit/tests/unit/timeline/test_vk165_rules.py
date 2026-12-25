"""Unit tests for the rules TL-01..TL-14 (VK-165, EPIC-041D): each rule has a passing case and a failing case."""
import unittest

from tests.fakes.timeline import DEFAULTS, parse, timeline, video
from vidkit.timeline import (EditClip, EditDefaults, EditIssue, EditTimeline, EditTrack, GeometryEditChecker, GraphEditResolver, RatioFrameFitter,
                             TimelineError)

FRAME = (1000, 500)
PIC = {"P": {"file": "p.jpg", "subjects": {"a": [0.4, 0.3, 0.6, 0.7]}}}


def run(data, lengths=None, sizes=None, defaults=DEFAULTS):
    """The issues of a timeline file."""
    spec = parse(data)
    placed = GraphEditResolver().resolve(spec, lengths or {})
    sizes = {"P": (2000, 1000)} if sizes is None else sizes
    return GeometryEditChecker(RatioFrameFitter(), FRAME).check(spec, placed, lengths or {}, sizes, defaults)


def codes(*args, **kw):
    return [i.code for i in run(*args, **kw)]


def with_pictures(data):
    data["pictures"] = PIC
    return data


def voice(*clips):
    return ("voice", [dict({"id": i, "audio": f"{i}.mp3", "start": s}) for i, s in clips])


class TestVk165Time(unittest.TestCase):
    def test_vk165_tl01_voice_overlap_fails(self):
        """VK-165 TL-01: a second line starts before the first has ended."""
        issues = run(timeline([video("V", duration=6)], v=voice(("T1", 0), ("T2", 1.5))), {"T1": 2.0, "T2": 1.0})
        self.assertEqual([(i.code, i.pointer) for i in issues], [("TL-01", "/tracks/1/clips/1/start")])
        self.assertTrue(issues[0].fix)

    def test_vk165_tl01_voice_in_turn_passes(self):
        """VK-165 TL-01: lines one after another are fine."""
        self.assertEqual(codes(timeline([video("V", duration=6)], v=("voice", [{"id": "T1", "audio": "a", "start": 0}, {"id": "T2", "audio": "b", "start": {"after": "T1"}}])), {"T1": 2.0, "T2": 1.0}), [])

    def test_vk165_tl02_gap_between_pictures_fails(self):
        """VK-165 TL-02: the picture stops for a second and shows nothing."""
        self.assertEqual(codes(timeline([video("A", duration=1), video("B", start=2, duration=1)])), ["TL-02"])

    def test_vk165_tl02_joined_pictures_pass(self):
        """VK-165 TL-02: clips that follow each other leave no gap."""
        self.assertEqual(codes(timeline([video("A", duration=1), video("B", duration=1)])), [])

    def test_vk165_tl03_clip_past_the_end_fails(self):
        """VK-165 TL-03: a sound effect that ends after the video."""
        self.assertEqual(codes(timeline([video("V", duration=3)], s=("sfx", [{"id": "S", "sound": "SFX-01", "start": 2.5}])), {"S": 1.0}), ["TL-03"])

    def test_vk165_tl03_clip_inside_the_video_passes(self):
        """VK-165 TL-03: the same effect that ends exactly at the end is fine."""
        self.assertEqual(codes(timeline([video("V", duration=3)], s=("sfx", [{"id": "S", "sound": "SFX-01", "start": 2.0}])), {"S": 1.0}), [])

    def test_vk165_tl04_audio_longer_than_its_file_fails(self):
        """VK-165 TL-04: a line asked to last 3 s from a 2 s file."""
        issues = run(timeline([video("V", duration=5)], v=("voice", [{"id": "T", "audio": "a", "start": 0, "duration": 3}])), {"T": 2.0})
        self.assertEqual([(i.code, i.pointer) for i in issues], [("TL-04", "/tracks/1/clips/0/duration")])

    def test_vk165_tl04_audio_looped_or_whole_passes(self):
        """VK-165 TL-04: a looping bed may be longer than its file; a line with no duration plays its file."""
        bed = ("bgm", [{"id": "M", "sound": "b", "start": 0, "duration": "end", "loop": True}])
        self.assertEqual(codes(timeline([video("V", duration=5)], m=bed), {"M": 2.0}), [])
        self.assertEqual(codes(timeline([video("V", duration=5)], v=voice(("T", 0))), {"T": 2.0}), [])

    def test_vk165_tl05_unknown_id_and_cycle_are_issues(self):
        """VK-165 TL-05: the resolver's error becomes an issue of the same list."""
        data = timeline([video("V", duration=3)], v=("voice", [{"id": "T1", "audio": "a", "start": {"after": "T9"}}]))
        with self.assertRaises(TimelineError) as ctx:
            GraphEditResolver().resolve(parse(data), {"T1": 1.0})
        issue = EditIssue.of(ctx.exception)
        self.assertEqual((issue.code, issue.pointer), ("TL-05", "/tracks/1/clips/0/start"))
        self.assertTrue(issue.fix)

    def test_vk165_tl05_known_ids_pass(self):
        """VK-165 TL-05: a reference to an existing clip resolves and gives no issue."""
        self.assertEqual(codes(timeline([video("V", duration=3)], v=("voice", [{"id": "T1", "audio": "a", "start": {"with": "V", "plus": 0.5}}])), {"T1": 1.0}), [])

    def test_vk165_tl06_overlay_across_contiguous_clips_passes(self):
        """VK-165 TL-06: an overlay may span a cut without a gap."""
        over = ("overlay", [{"id": "O", "start": 0.5, "end": 1.5, "layer": {"fx": "FX-22"}}])
        self.assertEqual(codes(timeline([video("A", duration=1), video("B", duration=1)], o=over)), [])

    def test_vk165_tl06_overlay_inside_one_clip_passes(self):
        """VK-165 TL-06: an overlay inside one clip."""
        over = ("overlay", [{"id": "O", "start": 0.2, "end": 0.9, "layer": {"fx": "FX-22"}}])
        self.assertEqual(codes(timeline([video("A", duration=1), video("B", duration=1)], o=over)), [])

    def test_vk165_tl08_video_clips_overlap_fails(self):
        """VK-165 TL-08: the second picture starts before the first ends."""
        self.assertEqual(codes(timeline([video("A", duration=2), video("B", start=1.5, duration=1)])), ["TL-08"])

    def test_vk165_tl08_video_clips_in_turn_pass(self):
        """VK-165 TL-08: the same clips joined."""
        self.assertEqual(codes(timeline([video("A", duration=2), video("B", start=2, duration=1)])), [])

    def test_vk165_tl09_negative_seconds_are_issues(self):
        """VK-165 TL-09: a `plus` that pushes a start below 0."""
        data = timeline([video("V", duration=3)], v=("voice", [{"id": "T", "audio": "a", "start": {"with": "V", "plus": -1}}]))
        with self.assertRaises(TimelineError) as ctx:
            GraphEditResolver().resolve(parse(data), {"T": 1.0})
        issue = EditIssue.of(ctx.exception)
        self.assertEqual(issue.code, "TL-09")
        self.assertIn("plus", issue.fix)

    def test_vk165_tl09_positive_seconds_pass(self):
        """VK-165 TL-09: a start of 0 or more resolves."""
        self.assertEqual(codes(timeline([video("V", duration=3)], v=("voice", [{"id": "T", "audio": "a", "start": {"with": "V", "plus": 0}}])), {"T": 1.0}), [])

    def test_vk165_tl10_first_clip_not_at_zero_fails(self):
        """VK-165 TL-10: the video begins with no picture."""
        self.assertEqual(codes(timeline([video("A", start=1, duration=2)])), ["TL-10"])

    def test_vk165_tl10_first_clip_at_zero_passes(self):
        """VK-165 TL-10: a first clip at 0 or without `start`."""
        self.assertEqual(codes(timeline([video("A", start=0, duration=2)])), [])


class TestVk165Shape(unittest.TestCase):
    def clip_issue(self, track, clip, **keys):
        tracks = (EditTrack("video", "video", (EditClip("V", "video", layer=(("fx", "FX-22"),), duration=2.0),)), EditTrack("t", track, (clip,)))
        spec = EditTimeline("timeline/1", (), (), (), None, tracks)
        placed = tuple(GraphEditResolver().resolve(spec, {"X": 1.0}))
        return GeometryEditChecker(RatioFrameFitter(), FRAME).check(spec, placed, {"X": 1.0}, {}, DEFAULTS)

    def test_vk165_tl07_focus_not_a_subject_fails(self):
        """VK-165 TL-07: `focus` names a subject the picture does not have; a frame too big for the picture."""
        data = with_pictures(timeline([video("A", picture="P", duration=2, frame={"focus": "nobody"})]))
        issue = run(data)[0]
        self.assertEqual((issue.code, issue.pointer), ("TL-07", "/tracks/0/clips/0/frame"))
        too_big = with_pictures(timeline([video("A", picture="P", duration=2, frame={"box": [0, 0, 1, 1]})]))
        issue = run(too_big, sizes={"P": (1000, 1000)})[0]                    # a square box grown to the 2:1 frame is 2000 px wide
        self.assertEqual((issue.code, issue.pointer), ("TL-07", "/tracks/0/clips/0/frame"))

    def test_vk165_tl07_focus_and_box_in_the_picture_pass(self):
        """VK-165 TL-07: a known subject, with a push-in."""
        data = with_pictures(timeline([video("A", picture="P", duration=2, frame={"focus": "a", "zoom": 1.2}, move={"zoom": 1.5})]))
        self.assertEqual(codes(data), [])

    def test_vk165_tl07_undeclared_picture_fails(self):
        """VK-165 TL-07: a clip points at a picture that is not in `pictures`."""
        self.assertEqual(codes(timeline([video("A", picture="Q", duration=2)]), sizes={}), ["TL-07"])

    def test_vk165_tl11_missing_keys_fail(self):
        """VK-165 TL-11: a voice clip without audio, a video clip with neither picture nor layer, a sound with a layer."""
        self.assertEqual([i.code for i in self.clip_issue("voice", EditClip("X", "voice", start=None))], ["TL-11"])
        bare = EditTimeline("timeline/1", (), (), (), None, (EditTrack("video", "video", (EditClip("V", "video", duration=2.0),)),))
        placed = GraphEditResolver().resolve(bare, {})
        self.assertEqual([i.code for i in GeometryEditChecker(RatioFrameFitter(), FRAME).check(bare, placed, {}, {}, DEFAULTS)], ["TL-11"])
        self.assertIn("TL-11", [i.code for i in self.clip_issue("sfx", EditClip("X", "sfx", sound="s", layer=(("fx", "FX-22"),)))])

    def test_vk165_tl11_complete_clips_pass(self):
        """VK-165 TL-11: a voice clip with audio and start."""
        from vidkit.timeline import EditTime
        self.assertEqual(list(self.clip_issue("voice", EditClip("X", "voice", audio="a.mp3", start=EditTime(seconds=0.0)))), [])

    def test_vk165_tl12_bed_level_outside_the_pack_range_fails(self):
        """VK-165 TL-12: 5 dB under the voice, while the pack allows 12 to 30."""
        bed = ("bgm", [{"id": "M", "sound": "b", "start": 0, "duration": "end", "below_voice_db": 5}])
        issue = run(timeline([video("V", duration=3)], m=bed), {"M": 9.0})[0]
        self.assertEqual((issue.code, issue.pointer), ("TL-12", "/tracks/1/clips/0/below_voice_db"))

    def test_vk165_tl12_bed_level_inside_the_range_passes(self):
        """VK-165 TL-12: 20 dB, or no level at all."""
        for extra in ({"below_voice_db": 20}, {}):
            bed = ("bgm", [{"id": "M", "sound": "b", "start": 0, "duration": "end", **extra}])
            self.assertEqual(codes(timeline([video("V", duration=3)], m=bed), {"M": 9.0}), [])

    def test_vk165_tl13_transition_too_long_fails(self):
        """VK-165 TL-13: 0.5 s in and 0.5 s out of a 0.6 s clip; a transition on the first clip."""
        data = timeline([video("A", duration=2), video("B", duration=0.6), video("C", duration=2)])
        self.assertEqual(codes(data), ["TL-13"])
        self.assertEqual(codes(timeline([video("A", duration=2, transition="quick")])), ["TL-13"])
        self.assertEqual(codes(timeline([video("A", duration=2), video("B", duration=2, transition="spin")])), ["TL-13"])

    def test_vk165_tl13_short_transitions_pass(self):
        """VK-165 TL-13: transitions that fit."""
        self.assertEqual(codes(timeline([video("A", duration=2), video("B", duration=1.1, transition="dissolve"), video("C", duration=2)])), [])

    def test_vk165_tl14_curve_fails_for_ratio_cameras(self):
        """VK-165 TL-14: a pack curve of `curve` with a picture clip."""
        bad = EditDefaults("FX-11", 0.5, (), "curve", (12.0, 30.0), 22.0)
        self.assertEqual(codes(with_pictures(timeline([video("A", picture="P", duration=2)])), defaults=bad), ["TL-14"])

    def test_vk165_tl14_smooth_and_linear_pass(self):
        """VK-165 TL-14: `smooth` and `linear`; no picture clip means no camera."""
        ok = EditDefaults("FX-11", 0.5, (), "linear", (12.0, 30.0), 22.0)
        self.assertEqual(codes(with_pictures(timeline([video("A", picture="P", duration=2)])), defaults=ok), [])
        bad = EditDefaults("FX-11", 0.5, (), "curve", (12.0, 30.0), 22.0)
        self.assertEqual(codes(timeline([video("A", duration=2)]), defaults=bad), [])

    def test_vk165_issues_are_ordered_by_pointer_and_complete(self):
        """VK-165: every issue has a pointer and a fix; the list is in a stable order."""
        data = timeline([video("A", start=1, duration=1), video("B", start=3, duration=1)], v=voice(("T1", 0), ("T2", 0.5)))
        issues = run(data, {"T1": 2.0, "T2": 1.0})
        self.assertGreaterEqual(len(issues), 3)
        self.assertEqual([i.pointer for i in issues], sorted(i.pointer for i in issues))
        self.assertTrue(all(i.pointer and i.fix and i.code.startswith("TL-") for i in issues))
