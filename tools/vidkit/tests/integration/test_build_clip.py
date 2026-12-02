import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from vidkit.audio import WaveTrackWriter
from vidkit.core import Composition
from vidkit.media import EncodeProfile, FallbackProbe, FfmpegEncoder, FfmpegInfoProbe, FfprobeProbe, MediaError
from vidkit.project import main


class TestBuildClip(unittest.TestCase):
    def test_build_command_produces_expected_clip(self):
        """VK-03, VK-31 (part): the real command builds a 1080x1920, 30 fps, 2 s clip with one video and one audio stream, and a manifest."""
        with tempfile.TemporaryDirectory() as tmp:
            self._check_real_build(Path(tmp))

    def _check_real_build(self, d):
        img = Image.new("RGB", (1600, 1200), (143, 140, 142))
        ImageDraw.Draw(img).rectangle((300, 500, 1300, 700), fill=(60, 70, 60))
        img.save(d / "in.png")
        code = main(["build", "--image", str(d / "in.png"), "--caption", "Short sword", "--source", "The Met", "--out", str(d / "out")])
        self.assertEqual(code, 0)
        facts = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()).facts(d / "out" / "skeleton.mkv")
        self.assertEqual((facts.width, facts.height, facts.video_streams, facts.audio_streams), (1080, 1920, 1, 1))
        self.assertAlmostEqual(facts.fps, 30.0, places=2)
        self.assertLessEqual(abs(facts.duration - 2.0), 1 / 30)
        manifest = json.loads((d / "out" / "vidkit-manifest.json").read_text())
        self.assertEqual(manifest["schema"], 1)
        self.assertEqual(manifest["output"]["file_name"], "skeleton.mkv")
        self.assertEqual(len(manifest["output"]["sha256_12"]), 12)

    def test_real_encoder_failure_is_a_media_error_naming_the_file(self):
        """VK-42: ffmpeg given an audio file that does not exist fails with a MediaError, and no partial video is left."""
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "o.mp4"
            with self.assertRaises(MediaError) as cm:
                FfmpegEncoder().encode(iter([b"\x00" * (2 * 2 * 3)]), Composition(2, 2, 30, 1.0), Path(tmp) / "nope.wav", out)
            self.assertIn("o.mp4", str(cm.exception))
            self.assertFalse(out.exists(), "a failed run must not leave a partial video")

    def test_failing_frame_source_leaves_no_half_written_file(self):
        """A frame generator that raises after one frame: the caller sees that error and no partial video remains."""
        def frames():
            yield b"\x00" * (2 * 2 * 3)
            raise RuntimeError("frame boom")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "o.mp4"
            with self.assertRaises(RuntimeError) as cm:
                FfmpegEncoder().encode(frames(), Composition(2, 2, 30, 1.0), None, out)
            self.assertEqual(str(cm.exception), "frame boom")
            self.assertFalse(out.exists())

    def test_ffprobe_errors_become_media_errors_naming_the_file(self):
        """VK-42: a garbage file, an audio-only file and a missing file give a MediaError that names the file."""
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "garbage.mp4").write_bytes(b"not a video")
            WaveTrackWriter().silence(d / "a.wav", 0.2)
            for name in ("garbage.mp4", "a.wav", "missing.mp4"):
                with self.assertRaises(MediaError) as cm:
                    FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()).facts(d / name)
                self.assertIn(name, str(cm.exception))

    def test_ffmpeg_only_probe_reads_a_real_clip(self):
        """The fallback works on a real ffmpeg output, so a machine without ffprobe still gets correct facts."""
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            WaveTrackWriter().silence(d / "a.wav", 1.0)
            FfmpegEncoder().encode(iter([b"\x10" * (16 * 16 * 3)] * 30), Composition(16, 16, 30, 1.0), d / "a.wav", d / "o.mp4")
            facts = FfmpegInfoProbe().facts(d / "o.mp4")
        self.assertEqual((facts.width, facts.height, facts.video_streams, facts.audio_streams), (16, 16, 1, 1))
        self.assertAlmostEqual(facts.fps, 30.0, places=1)
        self.assertLessEqual(abs(facts.duration - 1.0), 0.1)


class TestEncoderOutput(unittest.TestCase):
    def test_both_profiles_give_a_clip_of_the_composition_with_the_cap_respected(self):
        """VK-03, VK-32, D-028: the sample and the final profile both give 1 video stream of the composition's size, fps and length, under 50 MiB."""
        comp = Composition(64, 112, 30, 1.0)
        frames = [bytes([(i * 8) % 256, 90, 40]) * (64 * 112) for i in range(30)]
        with tempfile.TemporaryDirectory() as tmp:
            for profile in (EncodeProfile.sample(), EncodeProfile.final()):
                out = Path(tmp) / f"{profile.name}.mp4"
                FfmpegEncoder(profile=profile).encode(iter(frames), comp, None, out)
                facts = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()).facts(out)
                self.assertEqual((facts.width, facts.height, facts.video_streams, facts.audio_streams), (64, 112, 1, 0), profile.name)
                self.assertAlmostEqual(facts.duration, 1.0, delta=1 / 30)
                self.assertLess(out.stat().st_size, 50 * 1024 * 1024)

    def test_wrong_sized_frames_are_reported_not_hung(self):
        """VK-42: frames shorter than width x height x 3 bytes make ffmpeg fail or give no video; the encoder returns an error or a file, never hangs."""
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "o.mp4"
            try:
                FfmpegEncoder().encode(iter([b"\x00" * 5]), Composition(4, 4, 30, 1.0), None, out)
            except MediaError:
                self.assertFalse(out.exists())


class TestOtherFrameSize(unittest.TestCase):
    def test_build_command_makes_a_landscape_clip_when_asked(self):
        """D-076, VK-03, VK-34: the demo command builds a 1280 x 720 clip at 24 fps; no frame size is fixed in the tool."""
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            Image.new("RGB", (800, 600), (143, 140, 142)).save(d / "in.png")
            code = main(["build", "--image", str(d / "in.png"), "--caption", "A", "--source", "B", "--out", str(d / "o"), "--width", "1280", "--height", "720",
                         "--fps", "24", "--seconds", "1"])
            self.assertEqual(code, 0)
            facts = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()).facts(d / "o" / "skeleton.mkv")
            self.assertEqual((facts.width, facts.height), (1280, 720))
            self.assertAlmostEqual(facts.fps, 24.0, places=2)
