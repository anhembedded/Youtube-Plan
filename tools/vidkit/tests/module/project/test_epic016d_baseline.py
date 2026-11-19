"""Baseline comparison test for EPIC-016D (CR-1, CR-2).

Ensures that refactoring the scene file model, reader, and builder preserves 100%
of the scenes, layer types, spans, audio cues, and durations across all 8 production projects.
"""
import json
import unittest
from pathlib import Path

from vidkit.project.impl.json_project_loader import JsonProjectLoader
from vidkit.project.impl.video_build_cli import compose_video, load_pack

ROOT = Path(__file__).resolve().parents[5]
BASELINE_FILE = ROOT / "tools" / "vidkit" / "tests" / "fixtures" / "epic016d_baseline.json"


class TestEpic016dBaseline(unittest.TestCase):
    def test_baseline_matches_exactly_for_all_working_projects(self):
        self.assertTrue(BASELINE_FILE.is_file(), f"missing baseline fixture: {BASELINE_FILE}")
        with open(BASELINE_FILE, encoding="utf-8") as f:
            baseline = json.load(f)

        self.assertGreaterEqual(len(baseline), 8, "expected at least 8 projects in baseline")

        for project_name, expected in baseline.items():
            project_path = next((ROOT / "Docs" / "Niches").glob(f"**/produce/{project_name}"))
            project = JsonProjectLoader(ROOT).load(project_path)
            if not project.voice.is_file():
                continue
            pack = load_pack(project, ROOT)
            built, ctx, linter = compose_video(project, pack)

            # Check scene count and duration
            self.assertEqual(len(built.scene._scenes), len(expected["scenes"]), f"scene count mismatch for {project_name}")
            self.assertAlmostEqual(built.seconds, expected["duration"], places=2, msg=f"duration mismatch for {project_name}")

            # Check scenes and layers
            for s, s_exp in zip(built.scene._scenes, expected["scenes"]):
                self.assertEqual(s.name, s_exp["name"], f"scene name mismatch for {project_name}")
                layers = [type(l).__name__ for l in s.layers]
                self.assertEqual(layers, s_exp["layers"], f"layer types mismatch in {s.name} for {project_name}")
                spans = [list(l.span) for l in s.layers]
                for sp, sp_exp in zip(spans, s_exp["spans"]):
                    self.assertAlmostEqual(sp[0], sp_exp[0], places=3, msg=f"layer start mismatch in {s.name}")
                    self.assertAlmostEqual(sp[1], sp_exp[1], places=3, msg=f"layer end mismatch in {s.name}")

            # Check cues
            self.assertEqual(len(built.cues), len(expected["cues"]), f"cues count mismatch for {project_name}")
            for c, c_exp in zip(built.cues, expected["cues"]):
                self.assertEqual(c.path.name, c_exp["path"], f"cue file mismatch for {project_name}")
                self.assertAlmostEqual(c.start, c_exp["start"], places=3, msg=f"cue start mismatch for {c.path.name}")
                self.assertAlmostEqual(c.gain_db, c_exp["gain_db"], places=2, msg=f"cue gain mismatch for {c.path.name}")
                self.assertEqual(c.loop, c_exp["loop"], f"cue loop mismatch for {c.path.name}")
                if c_exp["seconds"] is None:
                    self.assertIsNone(c.seconds)
                else:
                    self.assertIsNotNone(c.seconds)
                    self.assertAlmostEqual(c.seconds, c_exp["seconds"], places=3)
                self.assertAlmostEqual(c.fade_in, c_exp["fade_in"], places=3)
                self.assertAlmostEqual(c.fade_out, c_exp["fade_out"], places=3)
