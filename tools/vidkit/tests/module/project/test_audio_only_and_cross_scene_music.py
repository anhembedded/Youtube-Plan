"""Module tests for --audio-only remux (VK-85) and cross-scene music (VK-86)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from vidkit.audio import SceneSpan
from vidkit.core import Composition, Loudness, MediaFacts, VidkitError
from vidkit.media import MediaRemuxer
from vidkit.project.contracts.video_builder import MomentResolver
from vidkit.project.impl.project_audio_planner import ProjectAudioPlanner
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.project.impl.video_build_cli import StandardBuildCommand, add_build_arguments
from vidkit.project.impl.video_make_cli import add_make_arguments
from vidkit.project.models.options import BuildOptions, MakeOptions
from vidkit.project.models.scene_model import SceneFileSpec, SceneMusicSpec, SceneSpec
from vidkit.project.models.video_project import VideoProject


class _FakeMeter:
    def mean_db(self, path: Path) -> float:
        return -20.0


class _FakeResolver(MomentResolver):
    def at(self, scene_name: str, moment: object) -> float:
        if moment == "end":
            return 5.0
        return float(moment)


class _FakeRemuxer(MediaRemuxer):
    def __init__(self) -> None:
        self.calls: list[tuple[Path, Path, Path]] = []

    def remux_audio(self, video_in: Path, audio_in: Path, video_out: Path, seconds: float, subtitle=None) -> None:
        self.calls.append((video_in, audio_in, video_out))


class TestAudioOnlyAndCrossSceneMusic(unittest.TestCase):
    """Module tests for VK-85 and VK-86."""

    def test_vk85_cli_flags_and_options_forwarding(self) -> None:
        import argparse
        bp = argparse.ArgumentParser()
        add_build_arguments(bp)
        self.assertTrue(bp.parse_args(["proj", "--audio-only"]).audio_only)
        mp = argparse.ArgumentParser()
        add_make_arguments(mp)
        self.assertTrue(mp.parse_args(["proj", "--audio-only"]).audio_only)
        mo = MakeOptions(folder=Path("proj"), audio_only=True)
        self.assertTrue(mo.to_build_options().audio_only)

    def test_vk85_render_or_remux_skips_renderer_and_validates_duration(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "out.mp4"
            track = Path(tmp) / "mix.wav"
            remuxer = _FakeRemuxer()
            probe = SimpleNamespace(facts=lambda _p: MediaFacts(1920, 1080, 30.0, 10.0, 1, 1))
            reporter = SimpleNamespace(info=lambda _m: None)
            cmd = StandardBuildCommand(None, None, reporter, None, probe, None, None, None, remuxer=remuxer)
            built = SimpleNamespace(seconds=10.0, scene=SimpleNamespace(composition=Composition(1920, 1080, 30, 10.0)))
            from vidkit.render import MonotonicStopwatch
            with self.assertRaises(VidkitError):
                cmd._render_or_remux(BuildOptions(folder=Path(tmp), audio_only=True), built, None, video, track, MonotonicStopwatch())
            video.write_bytes(b"mp4")
            cmd._render_or_remux(BuildOptions(folder=Path(tmp), audio_only=True), built, None, video, track, MonotonicStopwatch())
            self.assertEqual(len(remuxer.calls), 1)
            bad_built = SimpleNamespace(seconds=10.1, scene=SimpleNamespace(composition=Composition(1920, 1080, 30, 10.1)))
            with self.assertRaises(VidkitError):
                cmd._render_or_remux(BuildOptions(folder=Path(tmp), audio_only=True), bad_built, None, video, track, MonotonicStopwatch())

    def test_vk86_cross_scene_until_and_continue(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            voice = root / "voice.wav"
            voice.write_bytes(b"v")
            music_dir = root / "music"
            music_dir.mkdir()
            (music_dir / "BGM-01_theme.mp3").write_bytes(b"m")
            project = VideoProject(
                "VP-999", "demo", "AMN-13", "en", 1920, 1080, 30, root,
                root / "script.md", voice, root / "subs.srt", root / "img", root / "sfx",
                None, root / "build", music_dir=music_dir,
            )
            sc1 = SceneSpec("SC-1", music=(SceneMusicSpec("BGM-01", until_moment={"scene": "SC-2", "at": "end"}, fade=(1.0, 1.0)),))
            sc2 = SceneSpec("SC-2", music=(SceneMusicSpec("BGM-01", continue_prev=True, fade=(1.0, 1.5)),))
            spec = SceneFileSpec(scenes=(sc1, sc2), voice_mean_db=-16.0)
            spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0), "SC-2": SceneSpan("SC-2", 5.0, 10.0)}
            cues = ProjectAudioPlanner(_FakeMeter()).plan_sounds(spec, project, spans, _FakeResolver(), "scenes.json")
            music_cues = [c for c in cues if "BGM-01" in c.path.name]
            self.assertEqual(len(music_cues), 1)
            self.assertEqual(music_cues[0].start, 0.0)
            self.assertEqual(music_cues[0].seconds, 10.0)

    def test_vk86_continue_without_active_raises_and_reader_parses_continue(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            voice = root / "voice.wav"
            voice.write_bytes(b"v")
            music_dir = root / "music"
            music_dir.mkdir()
            (music_dir / "BGM-01_theme.mp3").write_bytes(b"m")
            project = VideoProject(
                "VP-999", "demo", "AMN-13", "en", 1920, 1080, 30, root,
                root / "script.md", voice, root / "subs.srt", root / "img", root / "sfx",
                None, root / "build", music_dir=music_dir,
            )
            sc1 = SceneSpec("SC-1", music=(SceneMusicSpec("BGM-01", continue_prev=True),))
            spec = SceneFileSpec(scenes=(sc1,), voice_mean_db=-16.0)
            spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0)}
            with self.assertRaises(VidkitError):
                ProjectAudioPlanner(_FakeMeter()).plan_sounds(spec, project, spans, _FakeResolver(), "scenes.json")
            diags: list = []
            parsed = SceneFileReader()._parse_music({"id": "BGM-01", "continue": True, "until": {"scene": "SC-2", "at": 2.0}}, "SC-1", "scenes.json", diags)
            self.assertTrue(parsed[0].continue_prev)
            self.assertEqual(parsed[0].until_moment, {"scene": "SC-2", "at": 2.0})

    def test_vk86_unknown_until_scene_raises_vidkit_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            voice = root / "voice.wav"
            voice.write_bytes(b"v")
            music_dir = root / "music"
            music_dir.mkdir()
            (music_dir / "BGM-01_theme.mp3").write_bytes(b"m")
            project = VideoProject(
                "VP-999", "demo", "AMN-13", "en", 1920, 1080, 30, root,
                root / "script.md", voice, root / "subs.srt", root / "img", root / "sfx",
                None, root / "build", music_dir=music_dir,
            )
            sc1 = SceneSpec("SC-1", music=(SceneMusicSpec("BGM-01", until_moment={"scene": "SC-99", "at": "end"}),))
            spec = SceneFileSpec(scenes=(sc1,), voice_mean_db=-16.0)
            spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0)}
            with self.assertRaises(VidkitError):
                ProjectAudioPlanner(_FakeMeter()).plan_sounds(spec, project, spans, _FakeResolver(), "scenes.json")


if __name__ == "__main__":
    unittest.main()
