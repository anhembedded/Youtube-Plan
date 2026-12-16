"""What a build delivers: burned words by format, the subtitle file, the record and the refusal of a new sound (VK-103, VK-104)."""
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from tests.module.project.test_video_builder import builder, make_project, scenes_file
from vidkit.audio import AudioError, DeliveryCueClipper, SrtReader, SrtWriter
from vidkit.core import VidkitError
from vidkit.fx import Dateline, SourceLineLayer, SubtitleLayer
from vidkit.project import BuildDeliveryFiles, CompositionDeliveryPolicy, JsonDeliveryRecord

SRT = "1\n00:00:00,000 --> 00:00:04,000\nOne two three four\n\n2\n00:00:04,000 --> 00:00:09,500\nFive six seven eight\n"
SETUP = (("SC-1", True, 48, 0.84, 0.12, False),)


def files() -> BuildDeliveryFiles:
    return BuildDeliveryFiles(CompositionDeliveryPolicy(), SrtReader(), SrtWriter(), DeliveryCueClipper(), JsonDeliveryRecord())


def deliver(project, suffix="", setup=SETUP, seconds=9.0) -> BuildDeliveryFiles:
    """A build that succeeded: the files are prepared and put in place."""
    made = files()
    made.prepare(project, suffix, setup, seconds)
    made.open()
    made.commit()
    (project.output / f"{project.name}{suffix}.mkv").write_bytes(b"video")
    return made


class DeliveryCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.short = make_project(self.tmp, scenes_file())
        self.short.subtitles.write_text(SRT, encoding="utf-8")
        self.long = replace(self.short, width=160, height=90)
        self.short.output.mkdir()


class TestLayersByFormat(DeliveryCase):
    def layers(self, project):
        return [p.layer for p in builder().build(project).scene.placed_layers()]

    def test_a_long_video_draws_no_words_and_keeps_its_source_lines(self):
        """VK-104: the composed scene is the one single frames and storyboards draw."""
        found = self.layers(self.long)
        self.assertFalse([x for x in found if isinstance(x, SubtitleLayer)])
        self.assertTrue([x for x in found if isinstance(x, SourceLineLayer)])

    def test_a_long_video_keeps_its_date_label(self):
        """VK-104"""
        data = scenes_file()
        data["scenes"][0]["layers"].append({"fx": "FX-20", "text": "1964"})
        (self.tmp / "scenes.json").write_text(__import__("json").dumps(data), encoding="utf-8")
        self.assertTrue([x for x in self.layers(self.long) if isinstance(x, Dateline)])

    def test_a_short_video_draws_words_and_a_silent_one_does_not(self):
        """VK-104"""
        self.assertEqual(len([x for x in self.layers(self.short) if isinstance(x, SubtitleLayer)]), 2)
        self.assertFalse([x for x in self.layers(replace(self.short, speech=False)) if isinstance(x, SubtitleLayer)])

    def test_a_scene_that_turns_words_off_is_in_the_setup_and_the_track_keeps_every_cue(self):
        """VK-104"""
        data = scenes_file()
        data["scenes"][0]["subtitles"] = False
        (self.tmp / "scenes.json").write_text(__import__("json").dumps(data), encoding="utf-8")
        built = builder().build(self.short)
        self.assertEqual([s[:2] for s in built.subtitle_setup], [("SC-1", False), ("SC-2", True)])
        self.assertEqual(len(deliver(self.short, setup=built.subtitle_setup).expected), 2)

    def test_a_square_frame_stops_the_composition(self):
        """VK-104"""
        with self.assertRaises(VidkitError):
            builder().build(replace(self.short, width=90, height=90))


class TestDeliveryFiles(DeliveryCase):
    def test_the_subtitle_file_is_cut_to_the_video_and_named_by_format_and_suffix(self):
        """VK-104: preview, draft and full builds; a long video embeds a default track, a short one writes the sidecar with 0 embedded tracks."""
        for suffix in ("", "_preview", "_draft"):
            short = deliver(self.short, suffix)
            self.assertEqual((short.srt.name, short.track, short.expected[-1].end), (f"t{suffix}_CC_youtube.srt", None, 9.0))
            self.assertTrue((self.short.output / f"t{suffix}_CC_youtube.srt").is_file())
            long_ = deliver(self.long, suffix)
            self.assertEqual((long_.srt.name, long_.track.default), (f"t{suffix}.srt", True))
            self.assertFalse((self.short.output / f"t{suffix}_CC_youtube.srt").exists())
        self.assertFalse(list(self.short.output.glob(".*.tmp.srt")))

    def test_without_speech_there_is_no_track_and_the_old_subtitle_file_goes(self):
        """VK-104"""
        deliver(self.short)
        silent = deliver(replace(self.short, speech=False))
        self.assertEqual((silent.srt, silent.track, silent.expected), (None, None, None))
        self.assertFalse(list(self.short.output.glob("*.srt")))

    def test_speech_with_no_cue_inside_the_video_is_an_error(self):
        """VK-103"""
        self.short.subtitles.write_text("1\n00:01:00,000 --> 00:01:02,000\nlate\n", encoding="utf-8")
        with self.assertRaises(AudioError):
            files().prepare(self.short, "", SETUP, 9.0)

    def test_the_input_subtitle_file_is_never_removed(self):
        """VK-104: a project whose input has the name of a delivery file keeps it."""
        inside = self.short.output / "t.srt"
        inside.write_text(SRT, encoding="utf-8")
        deliver(replace(self.short, subtitles=inside))
        self.assertEqual(inside.read_text(encoding="utf-8"), SRT)


class TestAudioOnly(DeliveryCase):
    def check(self, project, setup=SETUP):
        made = files()
        made.prepare(project, "", setup, 9.0)
        made.check_audio_only(project.output / "t.mkv")

    def snapshot(self):
        return {p.name: p.read_bytes() for p in self.short.output.iterdir()}

    def refused(self, project, setup=SETUP):
        before = self.snapshot()
        with self.assertRaises(VidkitError):
            self.check(project, setup)
        self.assertEqual(self.snapshot(), before)

    def test_only_an_old_mp4_or_no_record_is_refused(self):
        """VK-104"""
        (self.short.output / "t.mp4").write_bytes(b"old")
        self.refused(self.short)
        (self.short.output / "t.mkv").write_bytes(b"video")
        self.refused(self.short)

    def test_the_same_subtitles_pass_and_changed_times_speech_or_style_do_not(self):
        """VK-104"""
        deliver(self.short)
        self.check(self.short)
        self.refused(replace(self.short, speech=False))
        self.refused(self.short, (("SC-1", True, 60, 0.84, 0.12, False),))
        self.short.subtitles.write_text(SRT.replace("00:00:04,000 --> 00:00:09,500", "00:00:04,500 --> 00:00:09,500"), encoding="utf-8")
        self.refused(self.short)

    def test_changed_words_need_a_new_picture_only_when_they_are_drawn_in_it(self):
        """VK-104: refused for a short video, accepted for a long one."""
        deliver(self.short)
        self.short.subtitles.write_text(SRT.replace("three", "3"), encoding="utf-8")
        self.refused(self.short)
        self.short.subtitles.write_text(SRT, encoding="utf-8")
        deliver(self.long)
        self.long.subtitles.write_text(SRT.replace("three", "3"), encoding="utf-8")
        self.check(self.long)


if __name__ == "__main__":
    unittest.main()
