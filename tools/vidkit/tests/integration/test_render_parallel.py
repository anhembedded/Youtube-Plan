import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeStopwatch, make_ctx, make_picture
from vidkit.core import Composition
from vidkit.media import FallbackProbe, FfmpegEncoder, FfmpegInfoProbe, FfprobeProbe
from vidkit.niche import SingleObjectRequest, SingleObjectUseCase
from vidkit.render import FrameSceneRenderer, ParallelSceneRenderer


class TestParallelThroughFfmpeg(unittest.TestCase):
    def test_parallel_and_sequential_renders_give_clips_of_the_same_size_and_length(self):
        """VK-32, VK-03: a 1 s clip rendered on two worker processes through the real encoder has the composition's size, fps and length, and the
        same decoded content as the sequential render (same bytes in, same file out)."""
        comp = Composition(270, 480, 30, 1.0)
        scene = SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "Short sword", "The Met", comp))
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        with tempfile.TemporaryDirectory() as tmp:
            outs = {}
            for name, renderer in (("seq", FrameSceneRenderer(FakeStopwatch())), ("par", ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=5))):
                outs[name] = Path(tmp) / f"{name}.mp4"
                renderer.render(scene, make_ctx(), FfmpegEncoder(), None, outs[name])
                facts = probe.facts(outs[name])
                self.assertEqual((facts.width, facts.height, facts.video_streams), (270, 480, 1), name)
                self.assertAlmostEqual(facts.duration, 1.0, delta=1 / 30)
            self.assertEqual(outs["seq"].read_bytes(), outs["par"].read_bytes())


class TestSequenceThroughFfmpeg(unittest.TestCase):
    def test_two_scene_clip_with_a_crossfade_join_has_the_expected_duration(self):
        """VK-10, VK-11, VK-03: two 1 s scenes joined by a 6-frame crossfade give one 2 s clip (the join overlaps frames, it does not add time)."""
        from vidkit.core import PillowFrameBlender, SmoothStep
        from vidkit.scene import Crossfade, Join, SequentialScene, Slot
        comp = Composition(54, 96, 30, 1.0)
        a = SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "One", "The Met", comp))
        b = SingleObjectUseCase().build(SingleObjectRequest(make_picture(rect=(150, 100, 250, 220)), "Two", "The Met", comp))
        seq = SequentialScene("Q", Composition(54, 96, 30, 2.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(6, Crossfade(PillowFrameBlender()))], SmoothStep())
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "q.mp4"
            FrameSceneRenderer(FakeStopwatch()).render(seq, make_ctx(), FfmpegEncoder(), None, out)
            facts = probe.facts(out)
        self.assertEqual((facts.width, facts.height, facts.video_streams), (54, 96, 1))
        self.assertAlmostEqual(facts.duration, 2.0, delta=1 / 30)


class TestEveryEncoder(unittest.TestCase):
    def test_every_encoder_writes_the_file_and_leaves_none_on_failure(self):
        """VK-47, VK-42: each real encoder writes `out` from the frames it is given, and when the frame source fails the caller sees that error
        and no partial file remains (the shared contract for implementations of `Encoder`)."""
        from tests.contracts import check_samples
        from vidkit.render import Encoder
        comp = Composition(16, 16, 30, 0.5)
        for cls, enc in check_samples(self, Encoder, {FfmpegEncoder: FfmpegEncoder}):
            with self.subTest(cls.__name__), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "o.mp4"
                enc.encode(iter([b"\x20" * (16 * 16 * 3)] * 15), comp, None, out)
                self.assertTrue(out.is_file())

                def broken():
                    yield b"\x20" * (16 * 16 * 3)
                    raise RuntimeError("boom")
                bad = Path(tmp) / "bad.mp4"
                with self.assertRaises(RuntimeError):
                    enc.encode(broken(), comp, None, bad)
                self.assertFalse(bad.exists())


class TestEncoderCutShort(unittest.TestCase):
    def test_regression_short_audio_does_not_silently_cut_the_video(self):
        """Found by the independent review of EPIC-009O (2026-11-12): a 3 s video with 1 s of audio ended with exit 0 and a 1 s file, 20 frames never
        read (`-shortest`). Now the video keeps its length (3 s, all frames read) and the audio simply ends early; a longer audio is cut at the video's end."""
        from vidkit.audio import WaveTrackWriter
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        frame = b"\x20" * (16 * 16 * 3)
        with tempfile.TemporaryDirectory() as tmp:
            short_audio, long_audio = WaveTrackWriter().silence(Path(tmp) / "s.wav", 1.0), WaveTrackWriter().silence(Path(tmp) / "l.wav", 4.0)
            for name, seconds, wav, frames in (("short", 3.0, short_audio, 90), ("long", 2.0, long_audio, 60)):
                out = Path(tmp) / f"{name}.mp4"
                FfmpegEncoder().encode(iter([frame] * frames), Composition(16, 16, 30, seconds), wav, out)
                facts = probe.facts(out)
                self.assertAlmostEqual(facts.duration, seconds, delta=1 / 30, msg=name)
                self.assertEqual(facts.audio_streams, 1, name)

    def test_regression_frame_source_error_after_ffmpeg_started_leaves_no_file(self):
        """VK-42, found by the review of 2026-11-12 (incident: untested cleanup path): ffmpeg has already created the output when the frame source fails on frame 11; the encoder kills it and removes the file."""
        def frames():
            for _ in range(10):
                yield b"\x20" * (16 * 16 * 3)
            raise RuntimeError("source failed on frame 11")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "o.mp4"
            with self.assertRaises(RuntimeError):
                FfmpegEncoder().encode(frames(), Composition(16, 16, 30, 1.0), None, out)
            self.assertFalse(out.exists())
