"""Regression tests for SFX applied-gain boost cap, gain_mode and LINT-SFX-BOOST warning."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from vidkit.audio import SceneSpan
from vidkit.core import VidkitError
from vidkit.project.impl.project_audio_planner import ProjectAudioPlanner
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.project.models.niche_pack import NichePack
from vidkit.project.models.scene_model import SceneFileSpec, SceneSpec, SfxSpec, SoundLevelSpec


class _FixedResolver:
    def at(self, scene: str, moment) -> float:
        return float(moment)


def _plan_one(offset_db: float, file_mean_db: float, voice_db: float = -18.5, max_gain_db: float = 6.0):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sfx_file = root / "SFX-28_paper-rustle.mp3"
        sfx_file.write_bytes(b"ID3")
        voice_file = root / "voice.wav"
        voice_file.write_bytes(b"RIFF")
        pack = NichePack("TEST", sfx_max_gain_db=max_gain_db)
        rep = mock.Mock()
        planner = ProjectAudioPlanner(meter=None, pack=pack, reporter=rep)
        scene = SceneSpec("SC-14", "src", sfx=(SfxSpec("SFX-28", 1.0),))
        spec = SceneFileSpec(
            pictures={}, clips={}, scenes=(scene,),
            sound_levels={"SFX-28": SoundLevelSpec(offset_db=offset_db, file_mean_db=file_mean_db)},
            voice_mean_db=voice_db,
        )
        project = SimpleNamespace(voice=voice_file, music=None, music_dir=None, sounds=root)
        cues = planner.plan_sounds(spec, project, {"SC-14": SceneSpan("SC-14", 0.0, 10.0)}, _FixedResolver(), "timeline.json")
        return cues[1], planner.boost_warnings, rep


class TestSfxBoostCap(unittest.TestCase):
    def test_regression_sfx_quiet_file_boost_cap(self):
        """Regression (VP-907_vi SC-14, 2027-01-01): quiet SFX (-55 dB) with offset -15 dB on voice -18.5 dB used to get +21.5 dB; now capped at +6.0 dB with LINT-SFX-BOOST."""
        cue, warnings, rep = _plan_one(offset_db=-15.0, file_mean_db=-55.0, voice_db=-18.5, max_gain_db=6.0)
        self.assertEqual(cue.gain_db, 6.0)
        self.assertEqual(len(warnings), 1)
        self.assertEqual(warnings[0].code, "LINT-SFX-BOOST")
        self.assertEqual(warnings[0].severity, "warning")
        self.assertIn("+21.5 dB", warnings[0].message)
        self.assertIn("clamped to +6.0 dB", warnings[0].message)
        rep.warn.assert_called_once()
        rep.record_finding.assert_called_once()

    def test_normal_sfx_exact_boundary_zero_mean_and_custom_pack_cap(self):
        cue_ok, warnings_ok, _ = _plan_one(offset_db=-15.0, file_mean_db=-30.0, voice_db=-18.5, max_gain_db=6.0)
        self.assertAlmostEqual(cue_ok.gain_db, -3.5)
        self.assertEqual(warnings_ok, [])
        cue_exact, warnings_exact, _ = _plan_one(offset_db=-15.0, file_mean_db=-39.5, voice_db=-18.5, max_gain_db=6.0)
        self.assertAlmostEqual(cue_exact.gain_db, 6.0)
        self.assertEqual(warnings_exact, [])
        cue_zero, warnings_zero, _ = _plan_one(offset_db=-10.0, file_mean_db=0.0, voice_db=-18.5, max_gain_db=6.0)
        self.assertAlmostEqual(cue_zero.gain_db, -28.5)
        self.assertEqual(warnings_zero, [])
        cue_cap, warnings_cap, _ = _plan_one(offset_db=-15.0, file_mean_db=-55.0, voice_db=-18.5, max_gain_db=3.0)
        self.assertEqual(cue_cap.gain_db, 3.0)
        self.assertEqual(len(warnings_cap), 1)

    def test_gain_mode_absolute_invalid_and_scene_reader_key_accepted(self):
        data = {
            "version": 1, "pictures": {}, "clips": {},
            "sound_levels": {"SFX-28": [-18.0]},
            "scenes": [{"name": "SC-14", "source": "s", "sfx": [{"id": "SFX-28", "at": 1.0, "gain_mode": "absolute"}]}],
        }
        parsed = SceneFileReader().read_data(data, "scenes.json")
        self.assertEqual(parsed.scenes[0].sfx[0].gain_mode, "absolute")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "SFX-28_paper.mp3").write_bytes(b"ID3")
            (root / "voice.wav").write_bytes(b"RIFF")
            planner = ProjectAudioPlanner(meter=None, pack=NichePack("TEST", sfx_max_gain_db=6.0))
            project = SimpleNamespace(voice=root / "voice.wav", music=None, music_dir=None, sounds=root)
            scene_abs = SceneSpec("SC-14", "src", sfx=(SfxSpec("SFX-28", 1.0, gain_mode="absolute"),))
            spec = SceneFileSpec(pictures={}, clips={}, scenes=(scene_abs,), sound_levels={"SFX-28": SoundLevelSpec(-18.0, None)}, voice_mean_db=-18.5)
            cues = planner.plan_sounds(spec, project, {"SC-14": SceneSpan("SC-14", 0.0, 10.0)}, _FixedResolver(), "timeline.json")
            self.assertEqual(cues[1].gain_db, -18.0)
            scene_bad = SceneSpec("SC-14", "src", sfx=(SfxSpec("SFX-28", 1.0, gain_mode="bogus"),))
            spec_bad = SceneFileSpec(pictures={}, clips={}, scenes=(scene_bad,), sound_levels={"SFX-28": SoundLevelSpec(-18.0, None)}, voice_mean_db=-18.5)
            with self.assertRaises(VidkitError):
                planner.plan_sounds(spec_bad, project, {"SC-14": SceneSpan("SC-14", 0.0, 10.0)}, _FixedResolver(), "timeline.json")
