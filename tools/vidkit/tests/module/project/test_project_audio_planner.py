"""Module unit tests for ProjectAudioPlanner in pure isolation (EPIC-016D, AC6).

Ensures audio cues (voice, music bed, scene music, SFX) and loudness are planned
without requiring Pillow, image files, or camera factories.
"""
import unittest
from pathlib import Path

from vidkit.audio import LevelMeter, SceneSpan
from vidkit.project.contracts.video_builder import MomentResolver
from vidkit.core import SoundCue, VidkitError
from vidkit.project.impl.project_audio_planner import ProjectAudioPlanner
from vidkit.project.models.niche_pack import NichePack
from vidkit.project.models.scene_model import (
    BaseLayerSpec, LoudnessSpec, SceneFileSpec, SceneMusicSpec, SceneSpec, SfxSpec, SoundLevelSpec,
)
from vidkit.project.models.video_project import VideoProject


class MockLevelMeter(LevelMeter):
    def __init__(self, mean_return: float = -14.0) -> None:
        self.mean_return = mean_return
        self.measured: list[Path] = []

    def mean_db(self, path: Path) -> float:
        self.measured.append(path)
        return self.mean_return


class MockMomentResolver(MomentResolver):
    def at(self, scene: str, moment: object) -> float:
        if moment == "end":
            return 5.0
        return float(moment)


class TestProjectAudioPlanner(unittest.TestCase):
    def setUp(self) -> None:
        self.meter = MockLevelMeter(-14.0)
        self.pack = NichePack("default")
        self.planner = ProjectAudioPlanner(self.meter, self.pack)

    def _dummy_project(self, music_dir: Path | None = None, sounds: Path | None = None) -> VideoProject:
        folder = Path("demo")
        return VideoProject(
            id="VP-DEMO", name="demo", niche="AMN-8", lang="en",
            width=720, height=1280, fps=30,
            folder=folder, script=folder / "s.md", voice=folder / "v.mp3",
            subtitles=folder / "s.srt", images=folder / "images",
            sounds=sounds or (folder / "sounds"),
            legacy_segments=None, output=folder / "out.mp4",
            music_dir=music_dir
        )

    def test_plans_voice_cue_and_loudness(self):
        project = self._dummy_project()
        spec = SceneFileSpec(loudness=LoudnessSpec(-16.0, -1.5), scenes=())
        spans = {}
        resolver = MockMomentResolver()

        cues = self.planner.plan_sounds(spec, project, spans, resolver, "scenes.json")
        self.assertEqual(len(cues), 1)
        self.assertEqual(cues[0].path, project.voice)
        self.assertEqual(cues[0].start, 0.0)

        loudness = self.planner.plan_loudness(spec)
        self.assertIsNotNone(loudness)
        self.assertEqual(loudness.lufs, -16.0)
        self.assertEqual(loudness.true_peak_db, -1.5)

    def test_plans_scene_music_and_sfx_cues(self):
        tmp_dir = Path("build/tmp_audio_test")
        tmp_dir.mkdir(parents=True, exist_ok=True)
        music_file = tmp_dir / "BGM-01_epic.mp3"
        music_file.write_bytes(b"dummy_mp3")
        sfx_file = tmp_dir / "SFX-01_whoosh.mp3"
        sfx_file.write_bytes(b"dummy_sfx")

        try:
            project = self._dummy_project(music_dir=tmp_dir, sounds=tmp_dir)
            scene = SceneSpec(
                name="SC-1",
                sfx=(SfxSpec("SFX-01", at=1.0, seconds=2.0),),
                music=(SceneMusicSpec("BGM-01", from_moment=0.0, until_moment=5.0),)
            )
            spec = SceneFileSpec(
                sound_levels={"SFX-01": SoundLevelSpec(-10.0, -14.0)},
                voice_mean_db=-18.0,
                scenes=(scene,)
            )
            spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0)}
            resolver = MockMomentResolver()

            cues = self.planner.plan_sounds(spec, project, spans, resolver, "scenes.json")
            self.assertEqual(len(cues), 3)  # voice + music + sfx
            self.assertEqual(cues[0].path, project.voice)
            self.assertEqual(cues[1].path, music_file)
            self.assertEqual(cues[2].path, sfx_file)
            self.assertAlmostEqual(cues[2].start, 1.0)
            self.assertAlmostEqual(cues[2].seconds, 2.0)
        finally:
            music_file.unlink(missing_ok=True)
            sfx_file.unlink(missing_ok=True)
            tmp_dir.rmdir()

    def test_drowned_sfx_below_music_bed_raises_error(self):
        tmp_dir = Path("build/tmp_audio_test2")
        tmp_dir.mkdir(parents=True, exist_ok=True)
        bed_file = tmp_dir / "bed.mp3"
        bed_file.write_bytes(b"dummy_bed")
        sfx_file = tmp_dir / "SFX-01_whoosh.mp3"
        sfx_file.write_bytes(b"dummy_sfx")
        try:
            folder = Path("demo")
            project = VideoProject(
                id="VP-DEMO", name="demo", niche="AMN-8", lang="en",
                width=720, height=1280, fps=30,
                folder=folder, script=folder / "s.md", voice=folder / "v.mp3",
                subtitles=folder / "s.srt", images=folder / "images",
                sounds=tmp_dir, legacy_segments=None, output=folder / "out.mp4",
                music=bed_file
            )
            scene = SceneSpec(name="SC-1", sfx=(SfxSpec("SFX-01", at=1.0, seconds=2.0),))
            spec = SceneFileSpec(
                sound_levels={"SFX-01": SoundLevelSpec(-65.0, -14.0)},
                voice_mean_db=-18.0,
                music_below_db=28.0,
                scenes=(scene,)
            )
            spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0)}
            with self.assertRaises(VidkitError) as ctx:
                self.planner.plan_sounds(spec, project, spans, MockMomentResolver(), "scenes.json")
            self.assertIn("LINT-SFX-LEVEL", str(ctx.exception))
        finally:
            bed_file.unlink(missing_ok=True)
            sfx_file.unlink(missing_ok=True)
            tmp_dir.rmdir()

    def test_fx25_without_artillery_sfx_raises_sync_error(self):
        project = self._dummy_project()
        scene = SceneSpec(name="SC-1", layers=(BaseLayerSpec(fx="FX-25"),), sfx=())
        spec = SceneFileSpec(voice_mean_db=-18.0, scenes=(scene,))
        spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0)}
        with self.assertRaises(VidkitError) as ctx:
            self.planner.plan_sounds(spec, project, spans, MockMomentResolver(), "scenes.json")
        self.assertIn("LINT-SFX-SYNC", str(ctx.exception))

    def test_fx27_without_sonar_sfx_raises_sync_error(self):
        project = self._dummy_project()
        scene = SceneSpec(name="SC-1", layers=(BaseLayerSpec(fx="FX-27"),), sfx=())
        spec = SceneFileSpec(voice_mean_db=-18.0, scenes=(scene,))
        spans = {"SC-1": SceneSpan("SC-1", 0.0, 5.0)}
        with self.assertRaises(VidkitError) as ctx:
            self.planner.plan_sounds(spec, project, spans, MockMomentResolver(), "scenes.json")
        self.assertIn("LINT-SFX-SYNC", str(ctx.exception))

    def test_sfx_ceiling_blocks_loud_room_tone(self):
        """VK-84: ProjectAudioPlanner raises LINT-SFX-CEILING when SFX offset exceeds niche sound_max_offset_db."""
        import dataclasses, tempfile
        with tempfile.TemporaryDirectory() as td:
            tmp_dir = Path(td)
            (tmp_dir / "SFX-25_room-tone-quiet.mp3").write_bytes(b"")
            project = dataclasses.replace(self._dummy_project(), sounds=tmp_dir)
            from vidkit.project.models.niche_pack import LintSettings
            planner = ProjectAudioPlanner(self.meter, NichePack("AMN-13", lint=LintSettings(sound_max_offset_db={"SFX-25": -32.0})))
            scene = SceneSpec(name="SC-1", sfx=(SfxSpec("SFX-25", 0.0, 4.0),))
            spans = {"SC-1": SceneSpan("SC-1", 0.0, 4.0)}
            bad = SceneFileSpec(sound_levels={"SFX-25": SoundLevelSpec(-17.0, -30.0)}, voice_mean_db=-20.0, scenes=(scene,))
            with self.assertRaises(VidkitError) as ctx:
                planner.plan_sounds(bad, project, spans, MockMomentResolver(), "scenes.json")
            self.assertIn("LINT-SFX-CEILING", str(ctx.exception))
            good = SceneFileSpec(sound_levels={"SFX-25": SoundLevelSpec(-36.0, -30.0)}, voice_mean_db=-20.0, scenes=(scene,))
            cues = planner.plan_sounds(good, project, spans, MockMomentResolver(), "scenes.json")
            self.assertEqual(len(cues), 2)
