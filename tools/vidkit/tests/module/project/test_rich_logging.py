"""Tests for EPIC-058 Rich logging, SOLID seams, timestamps, phase events and FFmpeg progress."""
from __future__ import annotations

import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from vidkit.core import MessageSink, PhaseObserver, ProgressObserver, SoundCue, StructuredRecorder
from vidkit.media import parse_out_time_us
from vidkit.project.impl.audio_mix_cache import cached_mix
from vidkit.project.impl.composite_reporter import CompositeReporter, reporter_phase
from vidkit.project.impl.console_reporter import ConsoleReporter, format_stamp
from vidkit.project.impl.json_reporter import JsonReporter
from vidkit.project.impl.rich_console_reporter import RichConsoleReporter, make_terminal_reporter


class TestRichLogging(unittest.TestCase):
    def test_console_reporter_timestamps_phases_error_prefix_and_progress(self):
        out, err = io.StringIO(), io.StringIO()
        rep = ConsoleReporter(stream=out, err_stream=err, progress_interval=10.0)
        rep.phase_start("audio mix", "3 cues")
        rep.progress("audio mix", 2.0, 10.0, "2.0/10.0 s")
        rep.progress("audio mix", 4.0, 10.0, "4.0/10.0 s")  # throttled
        rep.progress("audio mix", 10.0, 10.0, "done")
        rep.phase_end("audio mix", 1.25)
        rep.warn("careful")
        rep.error("boom")
        rep.error("ERROR: already")
        text = out.getvalue()
        err_text = err.getvalue()
        self.assertRegex(text, r"\[\d{2}:\d{2}:\d{2} \+\d{2}:\d{2}\] phase audio mix start: 3 cues")
        self.assertIn("phase audio mix: 1.25 s", text)
        self.assertIn("20%", err_text)
        self.assertNotIn("40%", err_text)
        self.assertIn("100%", err_text)
        self.assertIn("WARNING: careful", err_text)
        self.assertIn("ERROR: boom", err_text)
        self.assertNotIn("ERROR: ERROR:", err_text)
        self.assertEqual(len(format_stamp(10.0, 75.0)), 17)
        self.assertIn("+01:05", format_stamp(10.0, 75.0))

    def test_rich_reporter_emits_ansi_escapes_markup_and_handles_multiple_tasks(self):
        out, err = io.StringIO(), io.StringIO()
        rep = RichConsoleReporter(stream=out, err_stream=err, force_terminal=True, color_system="truecolor")
        rep.phase_start("scene build")
        rep.info("hello [world]")
        rep.warn("WARNING: heads up")
        rep.error("ERROR: failed")
        rep.progress("[SC-1]", 1.0, 2.0, "[draft] 1.0/2.0 s")
        rep.progress("audio mix", 1.0, 4.0, "1.0/4.0 s")
        rep.progress("[SC-1]", 2.0, 2.0, "done")
        self.assertIsNotNone(rep._progress)  # audio mix still active
        rep.progress("audio mix", 4.0, 4.0, "done")
        self.assertIsNone(rep._progress)  # all tasks finished
        rep.progress("t2", 1.0, 2.0, "half")
        rep.error("ERROR: aborted")
        self.assertIsNone(rep._progress)
        rep.phase_end("scene build", 0.5)
        self.assertIn("\x1b[", out.getvalue())
        self.assertIn("hello [world]", out.getvalue())
        self.assertNotIn("WARNING: WARNING:", err.getvalue())
        self.assertNotIn("ERROR: ERROR:", err.getvalue())

    def test_make_reporter_respects_no_color_force_color_and_non_tty(self):
        buf = io.StringIO()
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("FORCE_COLOR", None)
            os.environ.pop("NO_COLOR", None)
            self.assertIsInstance(make_terminal_reporter(stream=buf, err_stream=buf), ConsoleReporter)
        with mock.patch.dict(os.environ, {"FORCE_COLOR": "1"}):
            os.environ.pop("NO_COLOR", None)
            self.assertIsInstance(make_terminal_reporter(stream=buf, err_stream=buf), RichConsoleReporter)
        with mock.patch.dict(os.environ, {"FORCE_COLOR": "1", "NO_COLOR": "1"}):
            self.assertIsInstance(make_terminal_reporter(stream=buf, err_stream=buf), ConsoleReporter)

    def test_json_reporter_adds_ts_elapsed_and_structured_phases(self):
        err = io.StringIO()
        rep = JsonReporter(err_stream=err)
        rep.info("hi")
        rep.phase_start("lint")
        rep.phase_end("lint", 0.42)
        msgs = rep.envelope("video-build", 0)["messages"]
        self.assertIn("ts", msgs[0])
        self.assertIn("elapsed_s", msgs[0])
        self.assertEqual(msgs[1]["phase"], "lint")
        self.assertEqual(msgs[2]["event"], "end")
        self.assertEqual(msgs[2]["seconds"], 0.42)
        self.assertRegex(err.getvalue(), r"\[\d{2}:\d{2}:\d{2} \+\d{2}:\d{2}\] hi")

    def test_composite_reporter_and_phase_context_manager(self):
        o1, e1, o2, e2 = io.StringIO(), io.StringIO(), io.StringIO(), io.StringIO()
        rep = CompositeReporter(ConsoleReporter(o1, e1), ConsoleReporter(o2, e2))
        phases: dict[str, float] = {}
        watch = mock.Mock(seconds=mock.Mock(side_effect=[10.0, 12.5]))
        with reporter_phase(rep, phases, "lint", watch):
            rep.info("checking")
        self.assertEqual(phases["lint"], 2.5)
        for text in (o1.getvalue(), o2.getvalue()):
            self.assertIn("phase lint start", text)
            self.assertIn("checking", text)
            self.assertIn("phase lint: 2.50 s", text)
        for sink in (ConsoleReporter(o1, e1), rep):
            self.assertIsInstance(sink, MessageSink)
            self.assertIsInstance(sink, PhaseObserver)
            self.assertIsInstance(sink, ProgressObserver)
            self.assertIsInstance(sink, StructuredRecorder)

    def test_cached_mix_uses_progress_mixer_protocol_and_legacy_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cue_file = root / "a.wav"
            cue_file.write_bytes(b"abc")
            rep = mock.Mock()

            class ModernMixer:
                called = False

                def mix_with_progress(self, cues, seconds, out, loudness=None, on_progress=None):
                    self.called = True
                    if on_progress is not None:
                        on_progress(1.0, seconds, "1.0/2.0 s")
                    out.write_bytes(b"wav")
                    return out

            mixer = ModernMixer()
            _, hit = cached_mix(mixer, [SoundCue(cue_file, 0.0)], 2.0, root / "mix.wav", None, rep)
            self.assertFalse(hit)
            self.assertTrue(mixer.called)
            rep.info.assert_any_call("audio mix cache miss: 1 cues, 2.0 s -> mix.wav")
            rep.progress.assert_any_call("audio mix", 1.0, 2.0, "1.0/2.0 s")

            class LegacyMixer:
                def mix(self, cues, seconds, out, loudness=None):
                    out.write_bytes(b"wav2")
                    return out

            _, hit2 = cached_mix(LegacyMixer(), [SoundCue(cue_file, 0.0)], 2.0, root / "mix2.wav", None, rep)
            self.assertFalse(hit2)

    def test_parse_out_time_us(self):
        self.assertEqual(parse_out_time_us("out_time_us=1500000\n"), 1.5)
        self.assertIsNone(parse_out_time_us("out_time_us=N/A"))
        self.assertIsNone(parse_out_time_us("out_time_us=²"))
        self.assertIsNone(parse_out_time_us("bitrate=128kbits/s"))
