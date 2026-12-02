import unittest
from pathlib import Path

from tests.fakes.doubles import FACTS_OK
from vidkit.core import MediaFacts
from vidkit.media import FallbackProbe, FfmpegInfoProbe, MediaError, ToolNotFound
from vidkit.qa import MediaProbe

BANNER = """Input #0, mov,mp4,m4a,3gp,3g2,mj2, from 'a.mp4':
  Duration: 00:00:02.00, start: 0.000000, bitrate: 100 kb/s
  Stream #0:0[0x1](und): Video: h264 (High) (avc1 / 0x31637661), yuv420p(tv, bt709, progressive), 1080x1920 [SAR 1:1 DAR 9:16], 30 fps, 30 tbr, 15360 tbn (default)
  Stream #0:1[0x2](und): Audio: aac (LC) (mp4a / 0x6134706D), 44100 Hz, mono, fltp, 69 kb/s (default)
"""


class Missing(MediaProbe):
    def facts(self, path):
        raise ToolNotFound("no ffprobe")


class Fixed(MediaProbe):
    def facts(self, path):
        return FACTS_OK


class TestInfoParser(unittest.TestCase):
    def test_banner_of_a_real_clip_is_parsed(self):
        """VK-51: the ffmpeg-only fallback reads size, fps, duration and stream counts from the banner (text taken from a real ffmpeg run)."""
        self.assertEqual(FfmpegInfoProbe.parse(BANNER, "a.mp4"), MediaFacts(1080, 1920, 30.0, 2.0, 1, 1, "mov,mp4,m4a,3gp,3g2,mj2"))

    def test_banner_without_a_video_stream_is_a_media_error_naming_the_file(self):
        """VK-51: a banner with no video stream is a MediaError that names the file."""
        with self.assertRaises(MediaError) as cm:
            FfmpegInfoProbe.parse("a.wav: Invalid data found when processing input", "a.wav")
        self.assertIn("a.wav", str(cm.exception))


class TestFallback(unittest.TestCase):
    def test_fallback_used_only_when_the_tool_is_missing(self):
        """VK-51: ffmpeg's banner is used only when ffprobe is missing; both missing is an error."""
        self.assertEqual(FallbackProbe(Missing(), Fixed()).facts(Path("a.mp4")), FACTS_OK)
        with self.assertRaises(MediaError):
            FallbackProbe(Missing(), Missing()).facts(Path("a.mp4"))
