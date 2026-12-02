import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.fakes.doubles import FakeMeter
from tests.module.project.test_video_project import make
from vidkit.core import MediaFacts, SubtitleStreamFacts
from vidkit.project import main
from vidkit.qa import Levels, SubtitleLine

SRT = "1\n00:00:00,000 --> 00:00:01,000\nhi there\n"


class FakeProbe:
    def facts(self, path):
        return MediaFacts(90, 160, 10.0, 5.0, 1, 1, "matroska,webm", (SubtitleStreamFacts("subrip", "eng", False, False),))


class FakeExtractor:
    def extract(self, video):
        return [SubtitleLine(0.0, 1.0, ("hi there",))]


def run_make(tmp: Path, folder: Path, subtitles=0, build=0, meter=None, extra=(), writes=True):
    """Run `video-make` with the render, the subtitle step and the meters replaced, so the order of the steps, the exit codes and the manifest are what is tested."""
    calls = []

    def fake_subtitles(args):
        calls.append("subtitles")
        return subtitles

    def fake_build(args, workers):
        calls.append("build")
        if not writes:
            return build
        (folder / "build").mkdir(exist_ok=True)
        (folder / "build" / "v.mkv").write_bytes(b"video" + str(build).encode())
        (folder / "build" / "v_CC_youtube.srt").write_text(SRT, encoding="utf-8")
        return build
    out = io.StringIO()
    with mock.patch("vidkit.project.impl.video_make_cli.run_video_subtitles", fake_subtitles), mock.patch("vidkit.project.impl.video_make_cli.run_video_build", fake_build), \
            mock.patch("vidkit.project.impl.video_make_cli.FallbackProbe", lambda *a: FakeProbe()), mock.patch("vidkit.project.impl.video_make_cli.FfmpegMeter", lambda: meter or FakeMeter()), \
            mock.patch("vidkit.project.impl.video_review_cli.FfmpegSubtitleExtractor", FakeExtractor), \
            contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = main(["video-make", str(folder), "--repo", str(tmp), "--no-sheets", *extra])
    return code, calls, out.getvalue()


def prepare(tmp: Path) -> Path:
    folder = make(tmp)
    video = tmp / "video"
    (video / "subs.srt").write_text(SRT, encoding="utf-8")
    (folder / "scenes.json").write_text("{}", encoding="utf-8")
    return folder


class TestVideoMake(unittest.TestCase):
    def test_the_steps_run_in_order_and_a_clean_review_writes_the_manifest_and_exits_0(self):
        """VK-31: `video-make` checks the inputs, makes the subtitles, builds, reviews and writes `build-manifest.json`, in that order; a clean review exits 0."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = prepare(tmp)
            code, calls, out = run_make(tmp, folder)
            self.assertEqual((code, calls), (0, ["subtitles", "build"]))
            self.assertLess(out.index("step 1"), out.index("step 2"))
            self.assertLess(out.index("step 3"), out.index("step 4"))
            self.assertLess(out.index("step 4"), out.index("step 5"))
            doc = json.loads((folder / "build-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual((doc["output"]["subtitle"]["srt_file"], doc["output"]["subtitle"]["burned"]), ("v_CC_youtube.srt", True))

    def test_a_failing_step_stops_the_pipeline_before_the_next_one_and_writes_no_manifest(self):
        """VK-31: a subtitle step that fails (exit 1) means no build and no manifest; a failing build means no review and no manifest."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = prepare(tmp)
            code, calls, _ = run_make(tmp, folder, subtitles=1)
            self.assertEqual((code, calls, (folder / "build-manifest.json").exists()), (1, ["subtitles"], False))
            code, calls, out = run_make(tmp, folder, build=1)
            self.assertEqual((code, calls, "step 4" in out, (folder / "build-manifest.json").exists()), (1, ["subtitles", "build"], False, False))

    def test_a_flag_row_exits_1_but_the_manifest_records_it(self):
        """VK-31: a build whose review has a FLAG row exits 1 and still writes the manifest, with the failing ids in `checks.flag`; `video-check` then warns about it."""
        import json
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = prepare(tmp)
            code, _, _ = run_make(tmp, folder, meter=FakeMeter(Levels(-20.0, 3.0, -3.0)))
            doc = json.loads((folder / "build-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual((code, doc["checks"]["flag"]), (1, ["AU-1"]))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                main(["video-check", str(folder), "--repo", str(tmp)])
            self.assertIn("MANIFEST-FLAG", out.getvalue())

    def test_subtitles_the_manifest_vouches_for_are_not_made_again_and_a_changed_voice_makes_them_again(self):
        """VK-31 (review of U): when a manifest exists and its inputs are unchanged the subtitle step is skipped (a fresh clone with odd file times does not remake
        approved subtitles); after the voice changes it runs; a failed rebuild leaves no manifest of the build before it."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = prepare(tmp)
            run_make(tmp, folder)
            code, calls, out = run_make(tmp, folder)
            self.assertEqual(calls, ["build"])
            self.assertIn("subtitles are kept", out)
            (tmp / "video" / "voice.mp3").write_text("a new voice", encoding="utf-8")
            self.assertEqual(run_make(tmp, folder)[1], ["subtitles", "build"])
            run_make(tmp, folder, build=1)
            self.assertFalse((folder / "build-manifest.json").exists())

    def test_a_refused_new_sound_keeps_the_manifest_and_a_replaced_video_that_fails_drops_it(self):
        """VK-104: `--audio-only` through `video-make`: a refusal changes nothing; a video that was replaced and then failed has no manifest any more."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = prepare(tmp)
            run_make(tmp, folder)
            manifest, video = folder / "build-manifest.json", folder / "build" / "v.mkv"
            before = (manifest.read_bytes(), video.read_bytes())
            self.assertEqual(run_make(tmp, folder, build=1, extra=("--audio-only",), writes=False)[0], 1)
            self.assertEqual((manifest.read_bytes(), video.read_bytes()), before)
            self.assertEqual(run_make(tmp, folder, build=1, extra=("--audio-only",))[0], 1)
            self.assertFalse(manifest.exists())

    def test_a_new_sound_followed_by_a_failing_review_leaves_no_manifest_of_the_old_file(self):
        """VK-104: the video was replaced, so the manifest of the file before it must not stay."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = prepare(tmp)
            run_make(tmp, folder)
            (folder / "build" / "v.mkv").write_bytes(b"older")
            with mock.patch("vidkit.project.impl.video_review_cli.StandardVideoReviewer.review", side_effect=OSError("disk")):
                self.assertEqual(run_make(tmp, folder, extra=("--audio-only",))[0], 1)
            self.assertFalse((folder / "build-manifest.json").exists())
