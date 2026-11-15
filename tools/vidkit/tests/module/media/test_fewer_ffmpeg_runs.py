import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

from tests.fakes.doubles import FakeGrabber
from vidkit.media import FfmpegFrameGrabber, FfmpegLevelMeter, FfmpegMeter
from vidkit.media.models.errors import MediaError
from vidkit.qa import GridSheetMaker

SUMMARY = "Summary:\n  I: -14.0 LUFS\n  LRA: 5.0 LU\n  Peak: -2.0 dBFS\n"


class TestFewerFfmpegRuns(unittest.TestCase):
    def test_the_loudness_of_a_file_is_measured_once(self):
        """VK-26, VK-31, EPIC-014B: video-make reads the loudness the review already measured: a second call on the same file starts no ffmpeg."""
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "v.mp4"
            video.write_bytes(b"one")
            meter = FfmpegMeter()
            done = subprocess.CompletedProcess([], 0, "", SUMMARY)
            with mock.patch.object(FfmpegMeter, "_run", return_value=done) as run:
                first, again = meter.levels(video), meter.levels(video)
                self.assertEqual((run.call_count, first, again.integrated), (1, again, -14.0))
                video.write_bytes(b"changed file")          # a changed file is measured again
                meter.levels(video)
                self.assertEqual(run.call_count, 2)

    def test_the_mean_level_of_a_sound_used_in_many_scenes_is_measured_once(self):
        """VK-23, VK-64, EPIC-014B: mean_db keys the answer by path, size and modified time; an error is never kept."""
        with tempfile.TemporaryDirectory() as tmp:
            sound = Path(tmp) / "s.wav"
            sound.write_bytes(b"x")
            meter = FfmpegLevelMeter()
            loud = subprocess.CompletedProcess([], 0, "", "mean_volume: -20.5 dB")
            with mock.patch("vidkit.media.impl.ffmpeg_audio._run", return_value=loud) as run:
                self.assertEqual((meter.mean_db(sound), meter.mean_db(sound), run.call_count), (-20.5, -20.5, 1))
            silent = subprocess.CompletedProcess([], 0, "", "mean_volume: -inf dB")
            quiet = Path(tmp) / "q.wav"
            quiet.write_bytes(b"y")
            with mock.patch("vidkit.media.impl.ffmpeg_audio._run", return_value=silent) as run:
                for _ in range(2):
                    with self.assertRaises(MediaError):
                        meter.mean_db(quiet)
                self.assertEqual(run.call_count, 2)

    def test_frames_come_back_in_the_order_asked_and_a_sheet_asks_for_them_together(self):
        """VK-27, VK-47, EPIC-014B: grab_many keeps the order of the seconds and gives what grab gives; GridSheetMaker uses it once for the whole sheet."""
        grabber = FfmpegFrameGrabber()
        seconds = [3.0, 1.0, 2.0, 9.0]
        with mock.patch.object(FfmpegFrameGrabber, "grab", side_effect=lambda p, s, w: None if s == 9.0 else Image.new("RGB", (4, 4), (int(s), 0, 0))):
            got = grabber.grab_many(Path("v.mp4"), seconds, 4)
        self.assertEqual([None if g is None else g.getpixel((0, 0))[0] for g in got], [3, 1, 2, None])
        fake = FakeGrabber(fail_at=(2.0,))
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(FakeGrabber, "grab_many", autospec=True, side_effect=FakeGrabber.grab_many) as many:
            sheets = GridSheetMaker(fake, tile=8, columns=2, per_sheet=4).make(Path("v.mp4"), [0.0, 1.0, 2.0, 3.0], Path(tmp))
        self.assertEqual((many.call_count, sheets.skipped), (1, (2.0,)))
