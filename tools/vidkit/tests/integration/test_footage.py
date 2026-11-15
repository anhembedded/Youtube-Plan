import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import make_ctx
from vidkit.core import PaddedLanczosSampler, PillowCanvas
from vidkit.fx import FootageLayer
from vidkit.media import FfmpegFootageSource, MediaError


def make_film(path: Path) -> None:
    """Three seconds at 10 frames a second: one second each of red, green and blue."""
    inputs = []
    for colour in ("red", "green", "blue"):
        inputs += ["-f", "lavfi", "-i", f"color=c={colour}:s=96x64:r=10:d=1"]
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", "[0][1][2]concat=n=3:v=1:a=0", "-pix_fmt", "yuv420p", path.as_posix()]
    subprocess.run(cmd, check=True, capture_output=True)


def dominant(image) -> int:
    pixel = image.convert("RGB").getpixel((image.size[0] // 2, image.size[1] // 2))
    return max(range(3), key=lambda k: pixel[k])


class TestFfmpegFootage(unittest.TestCase):
    def test_a_range_of_a_real_file_comes_out_as_frames_at_the_rate_asked_for(self):
        """VK-63: ffmpeg cuts one second of a three-second film (green) at 10 frames a second: about ten frames of the size of the film, all green; the whole film gives three colours
        in order; the second call finds the cut in the cache and does not cut again."""
        with tempfile.TemporaryDirectory() as tmp:
            film = Path(tmp) / "film.mp4"
            make_film(film)
            source = FfmpegFootageSource(Path(tmp) / "cache")
            whole = source.open(film, 0.0, 3.0, 10.0)
            self.assertIn(whole.frames, range(29, 32))
            self.assertEqual(whole.size, (96, 64))
            self.assertEqual([dominant(whole.frame(i)) for i in (2, 15, 27)], [0, 1, 2])
            green = source.open(film, 1.0, 1.0, 10.0)
            self.assertIn(green.frames, range(9, 12))
            self.assertEqual({dominant(green.frame(i)) for i in range(green.frames)}, {1})
            marker = next((Path(tmp) / "cache").glob("film_*/done.txt"))
            before = marker.stat().st_mtime_ns
            source.open(film, 0.0, 3.0, 10.0)
            self.assertEqual(marker.stat().st_mtime_ns, before)

    def test_a_start_past_the_end_and_a_file_that_is_not_a_video_are_errors(self):
        """VK-63, VK-42: a start after the last frame says the clip has no frames from there; a file ffmpeg cannot read says so and names the file."""
        with tempfile.TemporaryDirectory() as tmp:
            film, junk = Path(tmp) / "film.mp4", Path(tmp) / "junk.mp4"
            make_film(film)
            junk.write_bytes(b"this is not a video")
            source = FfmpegFootageSource(Path(tmp) / "cache")
            with self.assertRaises(MediaError) as late:
                source.open(film, 50.0, 1.0, 10.0)
            self.assertIn("no frames", str(late.exception))
            with self.assertRaises(MediaError) as bad:
                source.open(junk, 0.0, 1.0, 10.0)
            self.assertIn("junk.mp4", str(bad.exception))

    def test_the_layer_plays_the_real_clip_in_a_frame_by_time(self):
        """VK-63, VK-01: a footage layer over the real cut shows red, then green, then blue at the times they are in the film, and the same second gives the same bytes twice."""
        with tempfile.TemporaryDirectory() as tmp:
            film = Path(tmp) / "film.mp4"
            make_film(film)
            clip = FfmpegFootageSource(Path(tmp) / "cache").open(film, 0.0, 3.0, 10.0)
            layer = FootageLayer(clip, PaddedLanczosSampler(), "NARA", (0.0, 3.0))
            picked, shots = [], []
            for t in (0.3, 1.5, 2.7, 1.5):
                canvas = PillowCanvas((96, 54), (0, 0, 0))
                layer.draw(canvas, t, make_ctx())
                picked.append(dominant(canvas.image))
                shots.append(canvas.image.tobytes())
            self.assertEqual(picked, [0, 1, 2, 1])
            self.assertEqual(shots[1], shots[3])


    def test_a_stale_cut_is_replaced_the_frame_rate_is_free_and_pixels_are_made_square(self):
        """VK-63 (independent review, 2026-11-15): a folder left by an interrupted cut is replaced, not added to; 30 frames a second gives about 90 frames for 3 s; a film whose pixels are twice
        as wide as tall (SAR 2:1) comes out twice as wide."""
        with tempfile.TemporaryDirectory() as tmp:
            film = Path(tmp) / "film.mp4"
            make_film(film)
            source = FfmpegFootageSource(Path(tmp) / "cache")
            stale = source._folder(film, 0.0, 3.0, 30.0)
            stale.mkdir(parents=True)
            (stale / "99999.jpg").write_bytes(b"left behind")
            clip = source.open(film, 0.0, 3.0, 30.0)
            self.assertIn(clip.frames, range(88, 93))
            self.assertFalse((stale / "99999.jpg").exists())
            wide = Path(tmp) / "wide.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=red:s=48x64:r=10:d=1", "-vf", "setsar=2", "-pix_fmt", "yuv420p", wide.as_posix()], check=True, capture_output=True)
            self.assertEqual(source.open(wide, 0.0, 1.0, 10.0).size, (96, 64))


if __name__ == "__main__":
    unittest.main()

