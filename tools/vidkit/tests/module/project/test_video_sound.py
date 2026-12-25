"""Module tests for `video-sound`: cue kinds, the three mixes, the per-scene table and the `SOUND-*` findings (D-191 3.5, VK-110)."""
from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

from tests.fakes.doubles import FakeMeter
from tests.module.project.test_video_project import make
from vidkit.audio import SceneSpan
from vidkit.core import Loudness, SoundCue, SoundMixer, VidkitError
from vidkit.project import ToolRunner
from vidkit.media import FfmpegSoundMixer
from vidkit.project import JsonNichePackLoader, JsonProjectLoader, JsonReporter
from vidkit.project.impl import video_sound_cli
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.project.impl.scene_sound_report import DEFAULT_UNDER_MARGIN_DB, classify, cue_end, cue_row, has_voice, sound_findings, table_lines
from vidkit.project.impl.video_sound_cli import StandardSoundCommand
from vidkit.project.models.options import SoundOptions
from vidkit.project.models.scene_sound import SceneSound
from vidkit.qa import Levels

SCENES = {"pictures": {}, "scenes": [
    {"name": "SC-1", "music": {"id": "BGM-01", "from": 0.0, "until": "end"}, "sfx": [{"id": "SFX-02", "at": 1.0}], "layers": []},
    {"name": "SC-2", "layers": []}]}


class SpyMixer(SoundMixer):
    """Records each mix and writes nothing."""

    def __init__(self) -> None:
        self.calls: list[tuple[list, float, Path, Loudness | None]] = []

    def mix(self, cues, seconds, out, loudness=None):
        self.calls.append((list(cues), seconds, Path(out), loudness))
        return Path(out)


def scene(name="SC-1", voice=-28.0, music=-32.0, silences=()):
    return SceneSound(name, 0.0, 10.0, -14.0, -2.0, voice, music, None if voice is None or music is None else voice - music, tuple(silences), ())


class TestClassify(unittest.TestCase):
    def _project_and_spec(self, tmp: Path):
        folder = make(tmp)
        (folder / "scenes.json").write_text(json.dumps(SCENES), encoding="utf-8")
        project = JsonProjectLoader(tmp).load(folder)
        return project, SceneFileReader().read(folder / "scenes.json", "en")

    def test_voice_music_and_effects_are_told_by_their_file_not_their_folder(self):
        """VK-110: the voice file is the voice; `BGM-01_...` of a `music` entry is music; `SFX-02_...` of an `sfx` entry is an effect, though both sit in one folder."""
        with tempfile.TemporaryDirectory() as tmp:
            project, spec = self._project_and_spec(Path(tmp))
            shared = Path(tmp) / "sounds"
            self.assertEqual(classify(SoundCue(project.voice, 0.0), project, spec), "voice")
            self.assertEqual(classify(SoundCue(shared / "BGM-01_solemn.mp3", 0.0), project, spec), "music")
            self.assertEqual(classify(SoundCue(shared / "SFX-02_hit.mp3", 1.0), project, spec), "sfx")

    def test_the_project_music_bed_is_music_and_an_unknown_sound_is_an_error_with_a_fix(self):
        """VK-110: `project.music` is the bed; a file that is none of the four is an error naming it (a stop condition of the plan, not a guess)."""
        with tempfile.TemporaryDirectory() as tmp:
            project, spec = self._project_and_spec(Path(tmp))
            bed = Path(tmp) / "bed.mp3"
            self.assertEqual(classify(SoundCue(bed, 0.0), NS(voice=project.voice, music=bed), spec), "music")
            with self.assertRaises(VidkitError) as c:
                classify(SoundCue(Path(tmp) / "other.mp3", 0.0), project, spec)
            self.assertIn("other.mp3", str(c.exception))
            self.assertTrue(c.exception.fix)

    def test_a_cue_stops_with_its_seconds_its_loop_or_its_file(self):
        """VK-110 (review of 2026-12-01): `seconds` ends a cue; a loop runs to the end of the video; otherwise the cue ends when its file ends (the mixer cuts only with `seconds`), capped at the video, with a clip and a speed counted; unknown length: the end of the video."""
        cue = lambda **kw: SoundCue(Path("a.mp3"), 1.0, **kw)
        self.assertEqual(cue_end(cue(seconds=2.0), 10.0), 3.0)
        self.assertEqual(cue_end(cue(loop=True), 10.0, 1.5), 10.0)
        self.assertEqual(cue_end(cue(), 10.0, 1.5), 2.5)
        self.assertEqual(cue_end(cue(), 10.0, 30.0), 10.0)
        self.assertEqual(cue_end(cue(clip=(0.0, 2.0), speed=2.0), 10.0, 30.0), 2.0)
        self.assertEqual(cue_end(cue(), 10.0), 10.0)

    def test_a_cue_row_ends_at_its_length_or_the_end_of_the_video(self):
        """VK-110: `end` is `start + seconds`, or the end of the video for a cue with no length."""
        self.assertEqual(cue_row(SoundCue(Path("a.mp3"), 1.0, -6.0, seconds=2.0), "sfx", 10.0), {"file": "a.mp3", "kind": "sfx", "start": 1.0, "end": 3.0, "gain_db": -6.0})
        self.assertEqual(cue_row(SoundCue(Path("v.wav"), 0.0), "voice", 10.0)["end"], 10.0)


class TestFindings(unittest.TestCase):
    def test_music_too_close_to_the_voice_is_under_and_the_margin_is_the_slack(self):
        """VK-110: a voiced scene with music 20 dB under the voice, against a bed limit of 26 dB and a margin of 4: `SOUND-UNDER`; with a margin of 8 it passes."""
        s = [scene(voice=-28.0, music=-48.0)]
        (code, message, name, second, fix) = sound_findings(s, -45.0, 26.0, 30.0, 4.0)[0]
        self.assertEqual((code, name, second), ("SOUND-UNDER", "SC-1", 0.0))
        self.assertIn("20.0 dB", message)
        self.assertTrue(fix)
        self.assertEqual(sound_findings(s, -45.0, 26.0, 30.0, 8.0), [])

    def test_music_quieter_than_bed_ceiling_emits_sound_quiet(self):
        """VK-110: a voiced scene with music further below the voice than `bed_ceiling` emits `SOUND-QUIET`."""
        s = [scene(voice=-28.0, music=-50.0)]
        (code, message, name, second, fix) = sound_findings(s, -45.0, 8.0, 16.5, 4.0)[0]
        self.assertEqual((code, name, second), ("SOUND-QUIET", "SC-1", 0.0))
        self.assertIn("22.0 dB", message)
        self.assertTrue(fix)

    def test_a_scene_without_a_voice_or_without_music_has_no_sound_under(self):
        """VK-110: a silent scene is not counted as having a voice (its mean is near -91 dB, under the profile's silence level), and a scene without music has no difference to judge."""
        self.assertFalse(has_voice(scene(voice=-91.0), -45.0))
        self.assertEqual(sound_findings([scene(voice=-91.0, music=-100.0)], -45.0, 26.0, 30.0, 0.0), [])
        self.assertEqual(sound_findings([scene(voice=-28.0, music=None)], -45.0, 26.0, 30.0, 0.0), [])

    def test_a_silence_inside_a_scene_with_a_voice_is_found_and_not_in_a_scene_without_one(self):
        """VK-110: `SOUND-SILENCE` for each silence of the mix in a voiced scene."""
        (f,) = sound_findings([scene(music=None, silences=[(3.0, 4.5)])], -45.0, 26.0, 30.0, 6.0)
        self.assertEqual((f[0], f[2], f[3]), ("SOUND-SILENCE", "SC-1", 3.0))
        self.assertEqual(sound_findings([scene(voice=None, silences=[(3.0, 4.5)])], -45.0, 26.0, 30.0, 6.0), [])

    def test_the_table_has_a_line_a_scene_and_the_whole_video(self):
        """VK-110: the text form."""
        lines = table_lines([scene()], (-14.2, -2.0))
        self.assertEqual(len(lines), 3)
        self.assertIn("SC-1", lines[1])
        self.assertEqual(lines[2], "whole video: LUFS -14.2, peak -2.0")


class TestCommand(unittest.TestCase):
    def test_dialogue_windows_stop_at_open_ended_silence(self):
        meter = FakeMeter(levels=Levels(-14.0, 2.0, -2.0))
        meter.silence = lambda *args: [(1.0, None)]
        command = StandardSoundCommand(None, None, meter, SpyMixer(), JsonReporter())
        report = command._dialogue_metrics(Path("v.wav"), Path("b.wav"), 3.0)
        self.assertEqual([(row["start"], row["end"]) for row in report], [(0.0, 1.0)])

    def test_peak_findings_match_five_tuple_and_threshold(self):
        from vidkit.project.impl.dialogue_qc import peak_findings, summarize_dialogue
        self.assertEqual(peak_findings(-1.5), [])
        code, message, scene, second, fix = peak_findings(-0.5)[0]
        self.assertEqual(code, "SOUND-PEAK")
        self.assertIn("-0.50 dBTP", message)
        self.assertEqual(scene, "")
        self.assertEqual(second, 0.0)
        self.assertTrue(fix)
        self.assertEqual(summarize_dialogue([{"start": 0.0, "end": 1.0, "voice_lufs": -14.0},
                                             {"start": 1.0, "end": 3.0, "voice_lufs": -17.0}]), -16.0)

    def _run(self, tmp: Path, means, under_margin=None, runner=None, sfx_seconds=0.5):
        folder = make(tmp)
        (folder / "scenes.json").write_text(json.dumps(SCENES), encoding="utf-8")
        project = JsonProjectLoader(tmp).load(folder)
        shared = tmp / "sounds"
        cues = (SoundCue(project.voice, 0.0), SoundCue(shared / "BGM-01_solemn.mp3", 0.0, -20.0, seconds=5.0), SoundCue(shared / "SFX-02_hit.mp3", 1.0, -10.0, seconds=sfx_seconds))
        built = NS(cues=cues, seconds=10.0, loudness=Loudness(-14.0, -1.0), scene_spans=(SceneSpan("SC-1", 0.0, 5.0), SceneSpan("SC-2", 5.0, 10.0)), scene_file=SceneFileReader().read(folder / "scenes.json", "en"))
        mixer, meter, reporter = SpyMixer(), FakeMeter(levels=Levels(-14.2, 5.0, -2.0), means=means), JsonReporter()
        command = StandardSoundCommand(JsonProjectLoader(tmp), JsonNichePackLoader(tmp), meter, mixer, reporter, repo_finder=lambda p: tmp, runner=runner)
        with mock.patch.object(video_sound_cli, "compose_video", return_value=(built, None, None)), contextlib.redirect_stderr(io.StringIO()):
            code = command.run(SoundOptions(folder, repo=tmp, under_margin_db=under_margin))
        return code, reporter.envelope("video-sound", code), mixer, project

    def test_three_mixes_the_full_one_normalised_and_the_two_others_not(self):
        """VK-110: the full mix is made with the build's loudness; the voice-only and music-only mixes are made with none (`loudnorm` would flatten the real gap between them), each with only its own cues."""
        with tempfile.TemporaryDirectory() as tmp:
            _, _, mixer, project = self._run(Path(tmp), -30.0)
        (full, voice, music) = mixer.calls
        self.assertEqual((full[3], voice[3], music[3]), (Loudness(-14.0, -1.0), None, None))
        self.assertEqual(len(full[0]), 3)
        self.assertEqual([c.path for c in voice[0]], [project.voice])
        self.assertEqual([c.path.name for c in music[0]], ["BGM-01_solemn.mp3"])
        self.assertTrue(all(call[2].parent.name == "sound" for call in mixer.calls))

    def test_the_json_has_a_row_a_scene_with_levels_cues_and_whole_video(self):
        """VK-110: the `sound` key: each scene with its numbers and the cues heard in it (kind by file), `voice_over_music_db` the difference of the two means, `whole` from the full mix."""
        def means(name, start, end):
            return -28.0 if name.endswith("_voice.wav") else -40.0
        with tempfile.TemporaryDirectory() as tmp:
            code, out, _, _ = self._run(Path(tmp), means)
        self.assertEqual((code, out["status"]), (0, "ok"))
        sc1, sc2 = out["sound"]["scenes"]
        self.assertEqual((sc1["scene"], sc1["start"], sc1["end"], sc1["lufs"], sc1["peak_dbfs"]), ("SC-1", 0.0, 5.0, -14.2, -2.0))
        self.assertEqual([c["kind"] for c in sc1["cues"]], ["voice", "music", "sfx"])
        self.assertEqual((sc1["voice_mean_db"], sc1["music_mean_db"], sc1["voice_over_music_db"]), (-28.0, -40.0, 12.0))
        self.assertEqual([c["kind"] for c in sc2["cues"]], ["voice"])                 # the music entry ends with SC-1; SC-2 has none
        self.assertIsNone(sc2["music_mean_db"])
        self.assertEqual(out["sound"]["whole"], {"lufs": -14.2, "peak_dbfs": -2.0})
        self.assertEqual({o["kind"] for o in out["outputs"]}, {"sound-full", "sound-voice", "sound-music"})

    def test_a_short_effect_without_seconds_is_heard_only_where_its_file_plays(self):
        """VK-110 (review of 2026-12-01): an effect with no `seconds` ends when its file ends (asked of ffprobe through the runner): a 0.5 s file at 1 s is heard in SC-1 only; with no way to tell its length it is taken to play to the end of the video."""
        class Runner(ToolRunner):
            def run(self, command):
                return (0, "0.5" if "SFX-02" in command[-1] else "10")
        with tempfile.TemporaryDirectory() as tmp:
            _, short, _, _ = self._run(Path(tmp), -30.0, runner=Runner(), sfx_seconds=None)
        with tempfile.TemporaryDirectory() as tmp:
            _, unknown, _, _ = self._run(Path(tmp), -30.0, runner=None, sfx_seconds=None)
        self.assertEqual([c["kind"] for c in short["sound"]["scenes"][1]["cues"]], ["voice"])
        self.assertEqual([c["kind"] for c in unknown["sound"]["scenes"][1]["cues"]], ["voice", "sfx"])

    def test_a_scene_with_music_too_close_to_the_voice_gets_a_warning_and_the_exit_stays_0(self):
        """VK-110: `SOUND-UNDER` is a warning with the scene, second and fix; the exit code is 0. The default pack has a lower bed limit of 26 dB."""
        def means(name, start, end):
            return -28.0 if name.endswith("_voice.wav") else -35.0
        with tempfile.TemporaryDirectory() as tmp:
            code, out, _, _ = self._run(Path(tmp), means, under_margin=0.0)
        self.assertEqual(code, 0)
        (f,) = [f for f in out["findings"] if f["code"] == "SOUND-UNDER"]
        self.assertEqual((f["severity"], f["scene"], f["second"]), ("warning", "SC-1", 0.0))
        self.assertTrue(f["fix"])

    def test_the_default_margin_is_the_tools(self):
        """VK-110: with no `--under-margin` the tool's default applies."""
        self.assertGreater(DEFAULT_UNDER_MARGIN_DB, 0)


class TestMixerCommand(unittest.TestCase):
    def test_a_mix_without_loudness_has_no_loudnorm_and_with_loudness_it_has(self):
        """VK-110: the command of the voice-only and music-only mixes (loudness `None`) has no `loudnorm`; the full mix has."""
        cue = [SoundCue(Path("a.wav"), 0.0)]
        plain = " ".join(FfmpegSoundMixer.command("ffmpeg", cue, 3.0, Path("o.wav"), loudness=None))
        normed = " ".join(FfmpegSoundMixer.command("ffmpeg", cue, 3.0, Path("o.wav"), loudness=Loudness(-14.0, -1.0)))
        self.assertNotIn("loudnorm", plain)
        self.assertIn("loudnorm", normed)


if __name__ == "__main__":
    unittest.main()
