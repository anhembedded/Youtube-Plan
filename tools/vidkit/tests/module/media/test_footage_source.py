import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.media import FfmpegFootageSource, MediaError, SequenceFootageClip, ToolNotFound


def frames(folder: Path, colours) -> list[Path]:
    folder.mkdir(parents=True, exist_ok=True)
    out = []
    for i, c in enumerate(colours, 1):
        path = folder / f"{i:05d}.jpg"
        Image.new("RGB", (16, 8), c).save(path, quality=95)
        out.append(path)
    return out


class TestSequenceClip(unittest.TestCase):
    def test_frames_come_from_the_numbered_files_and_an_index_outside_the_run_gives_the_nearest(self):
        """VK-63: frame `i` is file `i`; a negative index gives the first frame and one past the end the last; size and rate are those given."""
        with tempfile.TemporaryDirectory() as tmp:
            files = frames(Path(tmp), [(250, 10, 10), (10, 250, 10), (10, 10, 250)])
            clip = SequenceFootageClip(files, (16, 8), 12.5)
            self.assertEqual((clip.frames, clip.size, clip.fps), (3, (16, 8), 12.5))
            dominant = lambda i: max(range(3), key=lambda k: clip.frame(i).getpixel((8, 4))[k])
            self.assertEqual([dominant(i) for i in (-5, 0, 1, 2, 9)], [0, 0, 1, 2, 2])

    def test_an_unreadable_frame_names_the_file_and_how_to_fix_it(self):
        """VK-63, VK-42: a frame file that is not a picture is a MediaError that names the file and says to delete the cache so the clip is cut again."""
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "00001.jpg"
            bad.write_bytes(b"not a picture")
            with self.assertRaises(MediaError) as caught:
                SequenceFootageClip([bad], (16, 8), 10.0).frame(0)
            self.assertIn("00001.jpg", str(caught.exception))
            self.assertIn("cache", str(caught.exception))


class TestFootageSourceWithoutFfmpeg(unittest.TestCase):
    def make(self, tmp, executable="no-such-ffmpeg-for-test"):
        film = Path(tmp) / "film.mp4"
        film.write_bytes(b"x")
        return FfmpegFootageSource(Path(tmp) / "cache", ffmpeg=executable), film

    def test_a_missing_file_and_impossible_ranges_are_errors_that_say_what_to_change(self):
        """VK-63, VK-42: a file that is not there, a negative start, no length or no frame rate stop with a message that names the file and the fix, before ffmpeg is looked for."""
        with tempfile.TemporaryDirectory() as tmp:
            source, film = self.make(tmp)
            for path, args in ((Path(tmp) / "none.mp4", (0.0, 1.0, 10.0)), (film, (-1.0, 1.0, 10.0)), (film, (0.0, 0.0, 10.0)), (film, (0.0, 1.0, 0.0))):
                with self.subTest(path.name, args=args):
                    with self.assertRaises(MediaError) as caught:
                        source.open(path, *args)
                    self.assertIn("fix:", str(caught.exception))

    def test_a_finished_cut_is_reused_without_running_ffmpeg_and_an_unfinished_one_is_cut_again(self):
        """VK-63: the folder of a range holds a marker when the cut finished; with the marker the frames are read from the cache (no ffmpeg needed), without it ffmpeg is needed
        (here it is missing, so the error is ToolNotFound); the folder name depends on the range."""
        with tempfile.TemporaryDirectory() as tmp:
            source, film = self.make(tmp)
            folder = source._folder(film, 2.0, 1.0, 10.0)
            frames(folder, [(1, 2, 3)] * 5)
            with self.assertRaises(ToolNotFound):
                source.open(film, 2.0, 1.0, 10.0)
            (folder / "done.txt").write_text("done\n", encoding="utf-8")
            clip = source.open(film, 2.0, 1.0, 10.0)
            self.assertEqual((clip.frames, clip.size, clip.fps), (5, (16, 8), 10.0))
            self.assertNotEqual(folder, source._folder(film, 3.0, 1.0, 10.0))
            self.assertNotEqual(folder, source._folder(film, 2.0, 1.0, 30.0))
            film.write_bytes(b"a longer film")
            self.assertNotEqual(folder, source._folder(film, 2.0, 1.0, 10.0))          # a changed file is cut again


if __name__ == "__main__":
    unittest.main()
