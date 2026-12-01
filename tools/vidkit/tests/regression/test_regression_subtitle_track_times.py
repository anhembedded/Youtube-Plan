import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from vidkit.media import FfmpegSubtitleExtractor

SRT = "1\n00:00:00,200 --> 00:00:00,700\nhello\n\n2\n00:00:00,900 --> 00:00:01,400\nagain\n"


class TestSubtitleTrackTimes(unittest.TestCase):
    def test_regression_the_track_read_back_keeps_its_times_when_the_audio_starts_before_zero(self):
        """`DL-3` flagged every build on the sample project (EPIC-034 review, 2026-12-01): AAC priming puts the start of the container at -0.021 s, and reading the track back with ffmpeg shifted every cue by
        +21 ms (0.221 instead of 0.200) so the words and times of the delivery SRT never matched; the extractor now keeps the packet times (`-copyts`)."""
        self.assertIsNotNone(shutil.which("ffmpeg"), "the media levels need ffmpeg (VIDKIT_SKIP_MEDIA=1 skips them on purpose)")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "cues.srt").write_text(SRT, encoding="utf-8")
            video = folder / "track.mkv"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "color=c=black:s=64x64:r=10:d=2", "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:d=2",
                            "-i", (folder / "cues.srt").as_posix(), "-map", "0:v", "-map", "1:a", "-map", "2:s", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-c:s", "srt",
                            video.as_posix()], check=True)
            cues = FfmpegSubtitleExtractor().extract(video)
        self.assertEqual([(round(c.start * 1000), round(c.end * 1000)) for c in cues], [(200, 700), (900, 1400)])


if __name__ == "__main__":
    unittest.main()
