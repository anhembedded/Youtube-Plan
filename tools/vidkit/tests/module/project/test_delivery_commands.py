"""The real build command with fake rendering: what it refuses, what it leaves alone and how it exits (VK-104, VK-105)."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from tests.fakes.doubles import FakeRunEstimator, RecordingReporter
from tests.module.project.test_video_builder import builder, make_project, scenes_file
from vidkit.core import MediaFacts
from vidkit.project import JsonReporter
from vidkit.project.impl import video_build_cli
from vidkit.project.impl.video_build_cli import StandardBuildCommand
from vidkit.project.models.options import BuildOptions
from vidkit.qa import CheckRow
from vidkit.audio import SrtReader, SrtWriter

SRT = "1\n00:00:00,000 --> 00:00:04,000\nOne two three four\n\n2\n00:00:04,000 --> 00:00:08,000\nFive six seven eight\n"


class TestBuildCommandDelivery(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.project = make_project(self.tmp, scenes_file())
        self.project.subtitles.write_text(SRT, encoding="utf-8")
        self.verdict, self.remuxed, self.size = "PASS", 0, (90, 160)
        self.reporter = RecordingReporter()

    def compose(self, project, _pack, **_kw):
        built = builder().build(project)
        return built, SimpleNamespace(), SimpleNamespace(run=lambda _s: ())

    def remux(self, video_in, audio, video_out, seconds, subtitle=None):
        self.remuxed += 1
        video_out.write_bytes(b"new sound")

    def run_build(self, audio_only=False, history=None):
        render = SimpleNamespace(render=lambda scene, ctx, enc, track, out: out.write_bytes(b"picture"))
        probe = SimpleNamespace(facts=lambda _p: MediaFacts(*self.size, 10.0, 9.0, 1, 1, "matroska,webm"))
        command = StandardBuildCommand(
            SimpleNamespace(load=lambda _f: self.project), SimpleNamespace(load=lambda _n: None), self.reporter, render, probe,
            SimpleNamespace(mix=lambda cues, seconds, out, loud: out), SrtReader(), SrtWriter(), lambda _f: self.tmp,
            remuxer=SimpleNamespace(remux_audio=self.remux), motion_preparer=SimpleNamespace(prepare=lambda *a: 0), run_estimator=FakeRunEstimator(), history_factory=history,
            delivery_checks=SimpleNamespace(rows=lambda *a: [CheckRow("DL-2", "track", "x", self.verdict)]))
        with patch.object(video_build_cli, "compose_video", self.compose), patch.object(video_build_cli, "make_encoder", lambda *a, **k: None), \
             patch.object(video_build_cli, "choose_codec", lambda *a, **k: "libx264"):
            return command.run(BuildOptions(self.tmp, repo=self.tmp, audio_only=audio_only))

    def snapshot(self):
        return {p.name: p.read_bytes() for p in self.project.output.iterdir() if p.suffix != ".wav"}

    def refused(self):
        before = self.snapshot()
        self.assertEqual((self.run_build(audio_only=True), self.remuxed), (1, 0))
        self.assertEqual(self.snapshot(), before)

    def test_a_new_sound_is_taken_when_nothing_in_the_picture_changed(self):
        """VK-104"""
        self.assertEqual(self.run_build(), 0)
        self.assertEqual((self.run_build(audio_only=True), self.remuxed), (0, 1))

    def test_changed_words_or_a_changed_scene_style_are_refused_and_nothing_is_touched(self):
        """VK-104: the style comes from the scene file through the real builder."""
        self.assertEqual(self.run_build(), 0)
        self.project.subtitles.write_text(SRT.replace("three", "THREE"), encoding="utf-8")           # only the letters: the words stay those of the script
        self.refused()
        self.project.subtitles.write_text(SRT, encoding="utf-8")
        data = scenes_file()
        data["scenes"][0]["subtitle"] = {"size": 60}
        (self.tmp / "scenes.json").write_text(json.dumps(data), encoding="utf-8")
        self.refused()

    def test_a_changed_frame_size_is_refused(self):
        """VK-104"""
        self.assertEqual(self.run_build(), 0)
        self.size = (180, 320)
        self.refused()

    def test_a_delivery_row_that_fails_makes_the_build_exit_1(self):
        """VK-105"""
        self.verdict = "FLAG"
        self.assertEqual(self.run_build(), 1)

    def test_regression_a_locked_subtitle_file_leaves_no_record_of_the_old_picture(self):
        """VK-104: a subtitle file that could not be replaced after a full build left the old record, so a new sound accepted stale burned words (D-070 review of TASK-021, 2026-11-30)."""
        self.assertEqual(self.run_build(), 0)
        self.project.subtitles.write_text(SRT.replace("three", "THREE"), encoding="utf-8")           # only the letters: the words stay those of the script
        with patch("vidkit.project.impl.build_delivery_files.os.replace", side_effect=PermissionError("locked")):
            self.assertEqual(self.run_build(), 1)
        self.project.subtitles.write_text(SRT, encoding="utf-8")
        self.refused()
        self.assertFalse(list(self.project.output.glob(".*.tmp.srt")))

    def test_vk112_a_history_that_cannot_be_written_does_not_fail_a_finished_build(self):
        """VK-112 (EPIC-034K review F-04): `run-times.jsonl` refusing the line after the video was written and checked: a warning and exit 0, not `ERROR` and exit 1."""
        class _Full:
            def latest(self, *a):
                return None

            def append(self, entry):
                raise OSError("disk full")
        self.assertEqual(self.run_build(history=lambda _out: _Full()), 0)
        self.assertTrue(any("not written" in w for w in self.reporter.warns), self.reporter.warns)
        self.assertEqual(self.reporter.errors, [])


class TestJsonRows(unittest.TestCase):
    def test_a_row_measured_twice_appears_once(self):
        """VK-105: `video-make` measures DL-1 to DL-3 in the build and again in the review."""
        report = JsonReporter()
        report.record_row("DL-1", "c", "a", "FLAG")
        report.record_row("DL-1", "c", "b", "PASS")
        self.assertEqual([(r["id"], r["value"]) for r in report.envelope("video-make", 0)["rows"]], [("DL-1", "b")])


if __name__ == "__main__":
    unittest.main()
