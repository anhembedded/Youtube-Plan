import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path

from tests.fakes.voices import seconds_of, write_voice
from vidkit.audio import SrtReader
from vidkit.project import main

SCRIPT = "## 2. Scenes\n| SC-1 | 0 | First line is here. Second line is here. |\n| SC-2 | 1 | Third line is here. Last line is here. |\n"


def make_project(tmp: Path) -> Path:
    """A project whose voice is a synthetic WAV of four tones (a real file, so ffmpeg reads it)."""
    video = tmp / "video"
    folder = video / "produce" / "VP-001_en"
    folder.mkdir(parents=True)
    (video / "script.md").write_text(SCRIPT, encoding="utf-8")
    write_voice(video / "voice.wav", [(1.0, 9000), (1.2, 12000), (1.1, 15000), (1.1, 20000)])
    (tmp / "Docs" / "Niches" / "N_test").mkdir(parents=True)
    (tmp / "Docs" / "Niches" / "N_test" / "pack.json").write_text('{"schema": 1}', encoding="utf-8")
    (video / "images").mkdir()
    (video / "sounds").mkdir()
    (folder / "project.json").write_text(json.dumps({"schema": 1, "id": "VP-001", "name": "v", "niche": "N", "lang": "en", "composition": {"width": 90, "height": 160, "fps": 10},
        "inputs": {"script": "../../script.md", "voice": "../../voice.wav", "subtitles": "../../v.srt", "images": "../../images", "sounds": "../../sounds"}, "output": "build"}), encoding="utf-8")
    return folder


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(list(argv))
    return code, out.getvalue(), err.getvalue()


class TestVoiceCommands(unittest.TestCase):
    def test_subtitles_are_made_when_missing_left_alone_when_fresh_and_made_again_when_the_voice_is_newer(self):
        """VK-24: `video-subtitles` writes the SRT when there is none, says nothing to do when it is newer than the voice and script, and makes it again (with a different
        time) once the voice file is newer; `--force` makes it anyway."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = make_project(tmp)
            srt = tmp / "video" / "v.srt"
            code, out, _ = run("video-subtitles", str(folder), "--repo", str(tmp))
            self.assertEqual((code, srt.is_file(), "wrote" in out), (0, True, True))
            first = [c.start for c in SrtReader().read(srt)]
            self.assertIn("nothing to do", run("video-subtitles", str(folder), "--repo", str(tmp))[1])
            voice = tmp / "video" / "voice.wav"
            write_voice(voice, [(1.0, 9000), (1.2, 12000), (1.1, 15000), (1.1, 20000)], lead=0.6)       # a new voice, a little later
            os.utime(voice, (srt.stat().st_atime + 9, srt.stat().st_mtime + 9))
            code, out, _ = run("video-subtitles", str(folder), "--repo", str(tmp))
            self.assertEqual((code, "wrote" in out), (0, True))
            self.assertAlmostEqual(SrtReader().read(srt)[0].start - first[0], 0.4, delta=0.06)
            self.assertIn("wrote", run("video-subtitles", str(folder), "--repo", str(tmp), "--force", "--out", str(tmp / "o.srt"))[1])
            self.assertTrue((tmp / "o.srt").is_file())

    def test_a_sentence_noted_for_a_listen_stops_the_write_until_accept(self):
        """VK-24: a voice whose first sentence is much longer than its words suggest prints a NOTE and exits 1 without writing; `--accept` writes it."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = make_project(tmp)
            write_voice(tmp / "video" / "voice.wav", [(0.3, 9000), (3.0, 12000), (0.3, 15000), (3.0, 20000)])
            code, out, err = run("video-subtitles", str(folder), "--repo", str(tmp))
            self.assertEqual(code, 1)
            self.assertIn("NOTE", out)
            self.assertFalse((tmp / "video" / "v.srt").exists())
            self.assertEqual(run("video-subtitles", str(folder), "--repo", str(tmp), "--accept")[0], 0)
            self.assertTrue((tmp / "video" / "v.srt").exists())

    def test_retime_writes_the_voice_with_the_pauses_asked_for_and_dropped_sentences_and_refuses_bad_values(self):
        """VK-21: `video-retime --drop 2 --sentence-gap 0.1` writes a shorter WAV than the input would give with the defaults; a negative pause and a drop of every
        sentence are errors (exit 1), and the voice file is unchanged."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = make_project(tmp)
            voice = tmp / "video" / "voice.wav"
            before = voice.read_bytes()
            plain, short = tmp / "a.wav", tmp / "b.wav"
            self.assertEqual(run("video-retime", str(folder), "--repo", str(tmp), "--out", str(plain))[0], 0)
            self.assertEqual(run("video-retime", str(folder), "--repo", str(tmp), "--out", str(short), "--drop", "2", "--sentence-gap", "0.1")[0], 0)
            self.assertLess(seconds_of(short), seconds_of(plain) - 1.2)
            self.assertEqual(run("video-retime", str(folder), "--repo", str(tmp), "--out", str(tmp / "c.wav"), "--sentence-gap", "-1")[0], 1)
            self.assertEqual(run("video-retime", str(folder), "--repo", str(tmp), "--out", str(tmp / "d.wav"), "--drop", "1,2,3,4")[0], 1)
            self.assertEqual(voice.read_bytes(), before)


class TestSubtitleArgs(unittest.TestCase):
    def test_regression_the_arguments_video_make_gives_to_the_subtitles_hold_every_option_of_the_command(self):
        """VK-24, VK-22: `video-make` calls the subtitle step without the command line; the namespace it builds must hold every option of `video-subtitles` (it once missed `--clips` and
        stopped with an AttributeError), with what the caller gives on top of the defaults."""
        import argparse
        from vidkit.project.impl.voice_cli import add_subtitle_arguments, subtitle_args
        parser = argparse.ArgumentParser()
        add_subtitle_arguments(parser)
        options = {a.dest for a in parser._actions if a.dest != "help"}
        args = subtitle_args(folder=Path("f"), accept=True, clips=Path("c"))
        self.assertLessEqual(options, set(vars(args)))
        self.assertEqual((args.accept, args.clips, args.force, args.longest_pauses), (True, Path("c"), False, []))


class TestJoinVoiceCommand(unittest.TestCase):
    def test_scene_clips_are_joined_into_the_projects_voice_and_a_missing_clip_names_its_scene(self):
        """VK-54: with the clips SC-1 and SC-2 (one for each scene of the script) next to the voice file, `video-join-voice` writes the voice as a WAV of their length plus the
        pauses of the pack, the clips are unchanged, and the subtitles can then be made from it; without the clip of SC-2 the command exits 1 and names SC-2."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = make_project(tmp)
            clips = tmp / "video" / "clips"
            clips.mkdir(exist_ok=True)
            (clips / "voice.wav").unlink(missing_ok=True)
            write_voice(clips / "SC-1.wav", [(2.4, 9000), (2.4, 12000)], gap=0.5, lead=0.0, tail=0.0)
            code, out, err = run("video-join-voice", str(folder), "--repo", str(tmp), "--clips", str(clips))
            self.assertEqual(code, 1)
            self.assertIn("SC-2", err)
            write_voice(clips / "SC-2.wav", [(2.4, 15000), (2.4, 9000)], gap=0.5, lead=0.0, tail=0.0)
            before = (clips / "SC-1.wav").read_bytes()
            code, out, err = run("video-join-voice", str(folder), "--repo", str(tmp), "--clips", str(clips), "--out", str(clips / "joined.wav"))
            self.assertEqual(code, 0, err)
            self.assertEqual((clips / "SC-1.wav").read_bytes(), before)
            expected = 0.15 + 2 * 5.3 + 1.1 + 0.4            # lead, two clips of 5.3 s (two tones and a pause), the pause before the last scene, the end
            self.assertAlmostEqual(seconds_of(clips / "joined.wav"), expected, delta=0.05)

    def test_subtitles_of_a_joined_voice_are_timed_clip_by_clip_and_a_voice_that_is_not_that_join_is_refused(self):
        """VK-24, VK-54: `video-subtitles --clips` on the voice `video-join-voice` wrote puts the sentences of each scene inside the place of its clip (the first caption is
        at the lead of 0.15 s, the third in the second clip, after 0.15 + 5.3 + 1.1 s); with other pauses than the join used the voice is not the join of the clips and the
        command exits 1 without writing."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = make_project(tmp)
            clips = tmp / "video" / "clips"
            clips.mkdir(exist_ok=True)
            write_voice(clips / "SC-1.wav", [(2.4, 9000), (2.4, 12000)], gap=0.5, lead=0.0, tail=0.0)
            write_voice(clips / "SC-2.wav", [(2.4, 15000), (2.4, 9000)], gap=0.5, lead=0.0, tail=0.0)
            self.assertEqual(run("video-join-voice", str(folder), "--repo", str(tmp), "--clips", str(clips), "--out", str(tmp / "video" / "voice.wav"))[0], 0)
            srt = tmp / "video" / "clip.srt"
            code, out, err = run("video-subtitles", str(folder), "--repo", str(tmp), "--clips", str(clips), "--force", "--out", str(srt))
            self.assertEqual(code, 0, out + err)
            cues = SrtReader().read(srt)
            self.assertAlmostEqual(cues[0].start, 0.15, delta=0.1)
            self.assertAlmostEqual(cues[2].start, 0.15 + 5.3 + 1.1, delta=0.1)
            bad = tmp / "video" / "bad.srt"
            code, out, err = run("video-subtitles", str(folder), "--repo", str(tmp), "--clips", str(clips), "--force", "--lead", "3", "--out", str(bad))
            self.assertEqual(code, 1)
            self.assertIn("join", err)
            self.assertFalse(bad.exists())
