"""Real ffmpeg: what is really inside a delivered video, through the commands and on short clips (VK-103, VK-104, VK-105)."""
import contextlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from vidkit.core import Composition, SubtitleTrack
from vidkit.media import EncodeProfile, FfmpegCommandBuilder, FfmpegEncoder, FfmpegInfoProbe, FfmpegRemuxer, FfmpegSubtitleExtractor, FfprobeProbe
from vidkit.project import main

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"
SRT = "1\n00:00:00,200 --> 00:00:00,900\nTi\u1ebfng Vi\u1ec7t: \u0111\u01b0\u1eddng, ngh\u0129a\n\n2\n00:00:01,200 --> 00:00:02,000\nl\u1eddi cu\u1ed1i\n"


def command(*args) -> tuple[int, dict]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = main([*map(str, args), "--json"])
    return code, json.loads(out.getvalue())


class TestEncodedTrack(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        (self.tmp / "a.srt").write_text(SRT, encoding="utf-8", newline="\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=d=2.5", str(self.tmp / "a.wav")], check=True)

    def encode(self, fps: int, default: bool) -> Path:
        out = self.tmp / f"v{fps}.mkv"
        track = SubtitleTrack(self.tmp / "a.srt", "vie", "Ti\u1ebfng Vi\u1ec7t", default)
        comp = Composition(160, 90, fps, 2.0)
        encoder = FfmpegEncoder(profile=EncodeProfile.sample(), builder=FfmpegCommandBuilder(subtitle=track))
        encoder.encode(iter([bytes(160 * 90 * 3)] * comp.frames), comp, self.tmp / "a.wav", out)
        return out

    def test_both_probes_read_the_container_the_flags_and_the_length_of_the_picture(self):
        """VK-103: 15, 30 and 60 fps: the length stays inside one frame although the sound's tail makes the container longer."""
        for fps, default in ((15, True), (30, False), (60, True)):
            out = self.encode(fps, default)
            for probe in (FfprobeProbe(), FfmpegInfoProbe()):
                facts = probe.facts(out)
                self.assertIn("matroska", facts.container)
                self.assertAlmostEqual(facts.duration, 2.0, delta=1 / fps, msg=f"{type(probe).__name__} {fps}")
                found = [(s.codec, s.language, s.default, s.forced) for s in facts.subtitles]
                self.assertEqual([f[1:] for f in found], [("vie", default, False)], f"{type(probe).__name__} {fps}")
                self.assertIn(found[0][0], ("subrip", "srt"))

    def test_vietnamese_words_come_back_and_the_colour_tags_stay(self):
        """VK-103"""
        out = self.encode(30, True)
        lines = FfmpegSubtitleExtractor().extract(out)
        self.assertEqual([c.lines[0] for c in lines], ["Ti\u1ebfng Vi\u1ec7t: \u0111\u01b0\u1eddng, ngh\u0129a", "l\u1eddi cu\u1ed1i"])
        probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_space,color_range", "-of", "json", str(out)],
                               capture_output=True, text=True, check=True)
        stream = json.loads(probe.stdout)["streams"][0]
        self.assertEqual((stream["color_space"], stream["color_range"]), ("bt709", "tv"))

    def test_regression_a_new_sound_keeps_the_last_cue_and_the_flags(self):
        """VK-103: a new sound muxed with `-shortest` and a copied track lost the last subtitle cue (design test of D-186, 2026-11-29)."""
        out = self.encode(30, True)
        track = SubtitleTrack(self.tmp / "a.srt", "vie", "Ti\u1ebfng Vi\u1ec7t", True)
        FfmpegRemuxer().remux_audio(out, self.tmp / "a.wav", out, 2.0, track)
        facts = FfprobeProbe().facts(out)
        self.assertEqual(([(s.language, s.default) for s in facts.subtitles], len(FfmpegSubtitleExtractor().extract(out))), ([("vie", True)], 2))
        self.assertAlmostEqual(facts.duration, 2.0, delta=1 / 30)


class TestCommands(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls._tmp.cleanup)
        cls.root = Path(cls._tmp.name) / "sample"
        shutil.copytree(SAMPLE, cls.root, ignore=shutil.ignore_patterns("build", "images", "clips", "sounds", "__pycache__"))
        env = {**__import__("os").environ, "PYTHONPATH": str(KIT)}
        subprocess.run([sys.executable, str(cls.root / "prepare.py")], check=True, env=env, capture_output=True)
        cls.project = cls.root / PROJECT
        (cls.project.parents[1] / "sounds").mkdir(exist_ok=True)
        assert command("video-subtitles", cls.project, "--force", "--accept", "--repo", cls.root)[0] == 0

    def make_long(self):
        file = self.project / "project.json"
        original = file.read_text(encoding="utf-8")
        self.addCleanup(file.write_text, original, encoding="utf-8")
        file.write_text(original.replace('"width": 540, "height": 960', '"width": 960, "height": 540'), encoding="utf-8")
        scenes = self.project / "scenes.json"
        kept = scenes.read_text(encoding="utf-8")
        self.addCleanup(scenes.write_text, kept, encoding="utf-8")
        data = json.loads(kept)
        for scene in data["scenes"]:                     # the cards of the tall sample lie on the source line of a wide frame
            scene["layers"] = [layer for layer in scene["layers"] if layer["fx"] not in ("FX-07", "FX-10", "FX-15")]
        scenes.write_text(json.dumps(data), encoding="utf-8")

    def rows(self, doc):
        return {r["id"]: r["verdict"] for r in doc["rows"] if r["id"].startswith(("DL-", "VO-"))}

    def test_a_short_video_is_delivered_and_reviewed_and_its_scene_clip_starts_at_zero(self):
        """VK-104, VK-105: a preview of the short sample through `video-make`, then one scene alone."""
        _, doc = command("video-make", self.project, "--quality", "preview", "--repo", self.root, "--no-sheets")
        self.assertEqual(self.rows(doc), {"DL-1": "PASS", "DL-2": "PASS", "DL-3": "PASS", "DL-4": "REVIEW", "DL-5": "REVIEW", "VO-1": "REVIEW"}, doc)
        self.assertTrue((self.project / "build" / "hello-object-2026_preview_CC_youtube.srt").is_file())
        code, doc = command("video-scene", self.project, "SC-2", "--quality", "preview", "--repo", self.root)
        self.assertEqual(code, 0, doc)
        clip = self.project / "build" / "scenes" / "hello-object-2026_SC-2_preview.mkv"
        self.assertLess(FfmpegSubtitleExtractor().extract(clip)[0].start, 1.0)
        self.assertFalse(list(clip.parent.glob("*.srt")))

    def test_a_long_video_takes_new_words_without_a_new_picture(self):
        """VK-103: full sample build of a wide frame, changed letters, then `--audio-only`."""
        self.make_long()
        code, doc = command("video-build", self.project, "--quality", "preview", "--repo", self.root)
        self.assertEqual(code, 0, doc)
        source = self.project.parents[1] / "clips" / "subtitles.srt"
        words = source.read_text(encoding="utf-8")
        self.addCleanup(source.write_text, words, encoding="utf-8")
        lines = words.split("\n")
        lines[2] = lines[2].upper()          # the words must still be those of the script, so only their letters change
        source.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        code, doc = command("video-build", self.project, "--quality", "preview", "--repo", self.root, "--audio-only")
        self.assertEqual(code, 0, doc)
        video = self.project / "build" / "hello-object-2026_preview.mkv"
        self.assertEqual(FfmpegSubtitleExtractor().extract(video)[0].lines, (lines[2],))
        self.assertTrue(FfprobeProbe().facts(video).subtitles[0].default)


if __name__ == "__main__":
    unittest.main()
