import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.audio import SrtReader
from vidkit.media import FfmpegFrameGrabber, FfmpegMeter, MediaError
from vidkit.project import main
from vidkit.qa import GridSheetMaker, MeterVideoChecks, ReviewProfile, SubtitleLine

ROOT = Path(__file__).resolve().parents[4]
PROBE = ROOT / ".agents" / "skills" / "review-video" / "scripts" / "probe.py"
SRT = "1\n00:00:00,500 --> 00:00:03,000\nA calm first line.\n\n2\n00:00:03,200 --> 00:00:03,700\nToo brief.\n"


def make_clip(path: Path, gain_db: float = -10.0) -> None:
    """A 6 s 270 x 480 clip at 30 fps: a moving picture that goes black from 2 s to 3 s and then freezes its last frame from 4 s; a tone that is silent from 3 s to 4 s."""
    video = "testsrc2=s=270x480:r=30:d=4,drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:enable='between(t,2,3)',tpad=stop_mode=clone:stop_duration=2,format=yuv420p"
    audio = f"sine=f=440:d=6,volume=enable='between(t,3,4)':volume=0,volume={gain_db}dB"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", video, "-f", "lavfi", "-i", audio, "-c:v", "libx264", "-c:a", "aac", "-t", "6", path.as_posix()], check=True)


class TestFfmpegMeter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.clip = Path(cls.tmp.name) / "clip.mp4"
        make_clip(cls.clip)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_black_freeze_and_silence_are_found_at_the_seconds_they_were_made(self):
        """VK-26 (VI-1, VI-2, AU-4): the black stretch 2 to 3 s, the freeze from 4 s and the silence 3 to 4 s are read back within a frame's tolerance."""
        meter = FfmpegMeter()
        (b0, b1), = meter.black(self.clip, 0.1, 0.98)
        self.assertTrue(abs(b0 - 2.0) < 0.1 and abs(b1 - 3.0) < 0.1, (b0, b1))
        (f0, _), = meter.freeze(self.clip, 1.5, 0.001)
        self.assertTrue(abs(f0 - 4.0) < 0.2, f0)
        (s0, s1), = meter.silence(self.clip, 0.8, -45.0)
        self.assertTrue(abs(s0 - 3.0) < 0.1 and abs(s1 - 4.0) < 0.1, (s0, s1))

    def test_loudness_follows_the_level_of_the_tone_and_luma_has_one_value_per_frame(self):
        """VK-26 (AU-1, MO-0): a tone 6 dB quieter reads 6 LU lower (within 0.3); 6 s at 30 fps give 180 values of luma and of change."""
        with tempfile.TemporaryDirectory() as tmp:
            quiet = Path(tmp) / "quiet.mp4"
            make_clip(quiet, gain_db=-16.0)
            loud, soft = FfmpegMeter().levels(self.clip), FfmpegMeter().levels(quiet)
        self.assertAlmostEqual(loud.integrated - soft.integrated, 6.0, delta=0.3)
        mean, change = FfmpegMeter().luma(self.clip)
        self.assertEqual((len(mean), len(change)), (180, 180))

    def test_a_file_that_is_not_a_video_names_the_file(self):
        """VK-42: measuring a text file is a MediaError that names the file."""
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "x.mp4"
            bad.write_text("not a video")
            with self.assertRaises(MediaError) as cm:
                FfmpegMeter().levels(bad)
        self.assertIn("x.mp4", str(cm.exception))

    def test_frames_are_grabbed_at_the_width_asked_for_and_one_sheet_holds_them(self):
        """VK-27: the grabber returns the frame scaled to 90 px wide (height in proportion), a second beyond the end gives None, a missing file is a MediaError naming it, and a sheet of
        the 6 seconds plus one second past the end is one page of 4 columns with that second listed as skipped."""
        grabber = FfmpegFrameGrabber()
        self.assertEqual(grabber.grab(self.clip, 1.0, 90).size, (90, 160))
        self.assertIsNone(grabber.grab(self.clip, 99.0, 90))
        with self.assertRaises(MediaError) as cm:
            grabber.grab(Path("missing.mp4"), 1.0, 90)
        self.assertIn("missing.mp4", str(cm.exception))
        with tempfile.TemporaryDirectory() as tmp:
            result = GridSheetMaker(grabber, tile=90).make(self.clip, [float(i) for i in range(6)] + [99.0], Path(tmp))
            with Image.open(result.pages[0]) as page:
                self.assertEqual((len(result.pages), page.size[0], result.skipped), (1, 360, (99.0,)))


class TestAgainstTheOldProbe(unittest.TestCase):
    def test_every_check_gives_the_same_verdict_as_probe_py_on_the_same_clip(self):
        """VK-26: the old `probe.py` and the new checks read the same clip: for every ID both report (audio, picture, motion and subtitle rows) the verdict is the
        same, and the new rows carry the same IDs the rubric uses."""
        with tempfile.TemporaryDirectory() as tmp:
            clip, srt = Path(tmp) / "clip.mp4", Path(tmp) / "clip.srt"
            make_clip(clip)
            srt.write_text(SRT, encoding="utf-8")
            old = subprocess.run([sys.executable, str(PROBE), str(clip), "--srt", str(srt), "--out", str(Path(tmp) / "old")], capture_output=True, text=True).stdout
            cues = [SubtitleLine(c.start, c.end, c.lines or (c.text,)) for c in SrtReader().read(srt)]
            new = MeterVideoChecks(FfmpegMeter(), ReviewProfile()).rows(clip, 6.0, 30.0, cues)
        verdicts = {}
        for line in old.splitlines():
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) == 4 and cells[0][:3] in ("AU-", "VI-", "MO-", "TX-"):
                verdicts[cells[0]] = cells[3]
        self.assertGreaterEqual(len(verdicts), 12)
        for row in new:
            with self.subTest(row.id):
                self.assertEqual(row.verdict, verdicts[row.id], row.id)
        self.assertEqual({r.id for r in new} - set(verdicts), set())

    def test_video_review_command_prints_the_table_writes_the_sheets_and_exits_1_on_a_flag(self):
        """VK-26, VK-27: `video-review` on the clip (loudness far from the target, black picture) prints the rows, writes one sheet per 12 seconds and exits 1 because
        of the FLAG rows; `--no-sheets` writes none."""
        import io
        from contextlib import redirect_stdout
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "clip.mp4"
            make_clip(clip)
            out = io.StringIO()
            with redirect_stdout(out):
                code = main(["video-review", str(clip), "--out", str(Path(tmp) / "s")])
            self.assertEqual(code, 1)
            self.assertIn("| VI-1 |", out.getvalue())
            self.assertEqual([p.name for p in sorted((Path(tmp) / "s").glob("*.png"))], ["sheet_01.png"])
            with redirect_stdout(io.StringIO()):
                main(["video-review", str(clip), "--out", str(Path(tmp) / "t"), "--no-sheets"])
            self.assertFalse((Path(tmp) / "t").exists())
