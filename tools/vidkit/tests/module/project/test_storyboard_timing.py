"""Module tests for estimated storyboard timing and SilentAudioPlanner (D-180, VK-101)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from vidkit.audio import EstimatedSubtitleReader, WordSceneAligner
from vidkit.core import VidkitError
from vidkit.project import JsonNichePackLoader, JsonProjectLoader
from vidkit.project.impl.silent_audio_planner import SilentAudioPlanner
from vidkit.project.impl.video_build_cli import compose_video, script_readers

KIT = Path(__file__).resolve().parents[3]
SAMPLE = KIT / "examples" / "sample-video"
SAMPLE_PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


class TestStoryboardTiming(unittest.TestCase):
    """VK-101: verify estimated cues align with sample script and SilentAudioPlanner builds without audio files."""

    def test_estimated_cues_align_with_the_sample_script(self):
        pack = JsonNichePackLoader(SAMPLE).load("DEMO_Sample")
        project = JsonProjectLoader(SAMPLE).load(SAMPLE / SAMPLE_PROJECT)
        voices, marks = script_readers(pack)
        cues = EstimatedSubtitleReader(voices, marks, project.script, project.lang, pack.pacing).read(project.subtitles)
        texts = voices.read(project.script)
        spans = WordSceneAligner().align(texts, cues, 0.0)
        self.assertEqual(len(spans), len(texts))

    def test_a_silent_planner_builds_without_sounds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
            env = dict(os.environ, PYTHONPATH=str(KIT))
            subprocess.run([sys.executable, str(root / "prepare.py")], check=True, env=env, capture_output=True)
            proj_dir = root / SAMPLE_PROJECT
            project = JsonProjectLoader(root).load(proj_dir)
            Path(project.subtitles).unlink(missing_ok=True)
            Path(project.voice).unlink(missing_ok=True)
            scenes_path = proj_dir / "scenes.json"
            data = json.loads(scenes_path.read_text(encoding="utf-8"))
            data["scenes"][0]["sfx"] = [{"id": "SFX-MISSING", "at": 0.0}]
            scenes_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
            pack = JsonNichePackLoader(root).load(project.niche)
            voices, marks = script_readers(pack)
            subs = EstimatedSubtitleReader(voices, marks, project.script, project.lang, pack.pacing)
            built, _, _ = compose_video(project, pack, subtitles=subs, audio_planner=SilentAudioPlanner())
            self.assertEqual(len(built.scene_spans), len(data["scenes"]))
            self.assertEqual(built.cues, ())

    def test_pack_refuses_a_zero_syllable_rate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
            pack_path = root / "Docs" / "Niches" / "DEMO_Sample" / "pack.json"
            pack_data = json.loads(pack_path.read_text(encoding="utf-8"))
            pack_data.setdefault("pacing", {})["syllables_per_second"] = 0
            pack_path.write_text(json.dumps(pack_data, indent=2), encoding="utf-8")
            with self.assertRaises(VidkitError):
                JsonNichePackLoader(root).load("DEMO_Sample")
