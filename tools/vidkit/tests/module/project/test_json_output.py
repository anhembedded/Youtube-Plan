"""Module tests for `--json` output mode (D-179, VK-100)."""
from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.project.impl.json_reporter import JsonReporter
from vidkit.project.impl.output_mode import run_with_json

KIT = Path(__file__).resolve().parents[3]
SAMPLE = KIT / "examples" / "sample-video"
SAMPLE_PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


class TestJsonOutput(unittest.TestCase):
    """Verify the schema-1 JSON envelope and `--json` wiring for `video-check` and `video-new`."""

    def test_envelope_has_every_field_and_status_rules(self):
        """VK-100: `JsonReporter.envelope` computes `ok`, `flag` (row/finding/exit_code) and `error`."""
        ok_rep = JsonReporter()
        ok_env = ok_rep.envelope("video-check", 0)
        self.assertEqual(set(ok_env), {"vidkit", "command", "status", "exit_code", "error", "findings", "rows", "outputs", "messages"})
        self.assertEqual(ok_env["vidkit"], 1)
        self.assertEqual(ok_env["status"], "ok")

        flag_row = JsonReporter()
        flag_row.record_row("AU-1", "Loudness", "-10 LUFS", "FLAG")
        self.assertEqual(flag_row.envelope("video-review", 0)["status"], "flag")

        flag_err = JsonReporter()
        flag_err.record_finding("LINT-TEST", "error", "broken", scene="SC-1", second=1.5, file="scenes.json", fix="fix it")
        self.assertEqual(flag_err.envelope("video-check", 0)["status"], "flag")

        flag_code = JsonReporter()
        self.assertEqual(flag_code.envelope("video-check", 1)["status"], "flag")

        err_rep = JsonReporter()
        err_rep.record_error("bad input", file="project.json", fix="check json")
        err_env = err_rep.envelope("video-check", 1)
        self.assertEqual(err_env["status"], "error")
        self.assertEqual(err_env["error"]["message"], "bad input")
        self.assertEqual(err_env["error"]["fix"], "check json")

    def test_json_mode_keeps_stdout_one_object_even_with_stray_prints(self):
        """VK-100: `run_with_json` redirects stray `print` and child fd-1 output to stderr."""
        code_snippet = "\n".join([
            "import subprocess, sys",
            "from vidkit.project.impl.json_reporter import JsonReporter",
            "from vidkit.project.impl.output_mode import run_with_json",
            "rep = JsonReporter()",
            "def run():",
            "    print('stray python print')",
            "    subprocess.run([sys.executable, '-c', \"print('child fd1 output')\"], check=True)",
            "    rep.info('structured info')",
            "    return 0",
            "raise SystemExit(run_with_json(rep, 'video-check', run))",
        ])
        env = dict(os.environ, PYTHONPATH=str(KIT))
        res = subprocess.run([sys.executable, "-c", code_snippet], env=env, capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)
        payload = json.loads(res.stdout)
        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["messages"], [{"level": "info", "text": "structured info"}])
        self.assertIn("stray python print", res.stderr)
        self.assertIn("child fd1 output", res.stderr)

    def test_video_check_json_matches_text_exit_code(self):
        """VK-100: `video-check --json` emits one JSON object matching text exit code and findings."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
            env = dict(os.environ, PYTHONPATH=str(KIT))
            subprocess.run([sys.executable, str(root / "prepare.py")], check=True, env=env, capture_output=True)
            project = str(root / SAMPLE_PROJECT)
            text_run = subprocess.run([sys.executable, "-m", "vidkit", "video-check", project, "--repo", str(root)], env=env, capture_output=True, text=True)
            json_run = subprocess.run([sys.executable, "-m", "vidkit", "video-check", project, "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(json_run.returncode, text_run.returncode)
            data = json.loads(json_run.stdout)
            self.assertEqual(data["vidkit"], 1)
            self.assertEqual(data["command"], "video-check")
            self.assertEqual(data["exit_code"], text_run.returncode)
            self.assertGreaterEqual(len(data["findings"]), 1)
            self.assertEqual(data["status"], "flag")

    def test_video_new_json_lists_outputs_and_errors(self):
        """VK-100: `video-new --json` records `project` outputs on success and `error` with `fix` on failure."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            niche = root / "Docs" / "Niches" / "AMN-99_Test"
            video = niche / "Videos" / "topic-2026"
            video.mkdir(parents=True)
            (niche / "Videos" / "README.md").write_text("# Videos\n\n| Id | Folder |\n| :--- | :--- |\n", encoding="utf-8")
            env = dict(os.environ, PYTHONPATH=str(KIT))

            ok_run = subprocess.run([sys.executable, "-m", "vidkit", "video-new", str(video), "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(ok_run.returncode, 0, ok_run.stderr)
            ok_data = json.loads(ok_run.stdout)
            self.assertEqual(ok_data["status"], "ok")
            self.assertGreaterEqual(len(ok_data["outputs"]), 3)
            self.assertTrue(all(o["kind"] == "project" for o in ok_data["outputs"]))

            bad_run = subprocess.run([sys.executable, "-m", "vidkit", "video-new", str(video), "--size", "bad", "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(bad_run.returncode, 1)
            bad_data = json.loads(bad_run.stdout)
            self.assertEqual(bad_data["status"], "error")
            self.assertTrue(bad_data["error"]["message"])
            self.assertTrue(bad_data["error"]["fix"])

    def _prepare_sample(self, tmp: str) -> tuple[Path, str, dict[str, str]]:
        root = Path(tmp) / "sample"
        shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(root / "prepare.py")], check=True, env=env, capture_output=True)
        project = str(root / SAMPLE_PROJECT)
        subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", project, "--repo", str(root)], check=True, env=env, capture_output=True)
        return root, project, env

    def test_video_build_lint_only_json_lists_findings_and_errors(self):
        """VK-100: `video-build --lint-only --json` emits findings, and `status == 'error'` on broken scenes.json."""
        with tempfile.TemporaryDirectory() as tmp:
            root, project, env = self._prepare_sample(tmp)
            ok_run = subprocess.run([sys.executable, "-m", "vidkit", "video-build", project, "--lint-only", "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(ok_run.returncode, 0, ok_run.stderr)
            ok_data = json.loads(ok_run.stdout)
            self.assertEqual(ok_data["command"], "video-build")
            self.assertIn(ok_data["status"], ("ok", "flag"))
            scenes = Path(project) / "scenes.json"
            scenes.write_text(scenes.read_text(encoding="utf-8").rstrip()[:-1], encoding="utf-8")
            bad_run = subprocess.run([sys.executable, "-m", "vidkit", "video-build", project, "--lint-only", "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(bad_run.returncode, 1)
            bad_data = json.loads(bad_run.stdout)
            self.assertEqual(bad_data["status"], "error")
            self.assertTrue(bad_data["error"]["fix"])

    def test_video_scene_json_lists_the_clip(self):
        """VK-100: `video-scene --json` records `clip` outputs."""
        with tempfile.TemporaryDirectory() as tmp:
            root, project, env = self._prepare_sample(tmp)
            run = subprocess.run([sys.executable, "-m", "vidkit", "video-scene", project, "SC-1", "--quality", "preview", "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            data = json.loads(run.stdout)
            self.assertEqual(data["command"], "video-scene")
            self.assertTrue(any(o["kind"] == "clip" for o in data["outputs"]))

    def test_video_make_json_has_rows_sheets_video_and_manifest(self):
        """VK-100: `video-make --json` emits one JSON object with rows, sheets, video and manifest."""
        with tempfile.TemporaryDirectory() as tmp:
            root, project, env = self._prepare_sample(tmp)
            run = subprocess.run([sys.executable, "-m", "vidkit", "video-make", project, "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            data = json.loads(run.stdout)
            self.assertEqual(data["command"], "video-make")
            self.assertEqual(data["status"], "ok")
            self.assertGreater(len(data["rows"]), 0)
            kinds = {o["kind"] for o in data["outputs"]}
            self.assertTrue({"video", "sheet", "manifest"}.issubset(kinds), kinds)

    def test_no_console_reporter_is_built_outside_defaults(self):
        """VK-100: CLI modules inject `reporter` rather than hardcoding `ConsoleReporter()`."""
        impl_dir = KIT / "vidkit" / "project" / "impl"
        for path in sorted(impl_dir.glob("*.py")):
            if path.name in ("cli.py", "output_mode.py", "console_reporter.py", "fx_demo_cli.py"):
                continue
            for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if "ConsoleReporter()" in line:
                    self.assertRegex(line, r"or ConsoleReporter\(\)", f"{path.name}:{lineno}: {line}")

    def test_video_frame_json_lists_frame_outputs(self):
        """VK-100: `video-frame --json` lists every rendered `frame` output."""
        with tempfile.TemporaryDirectory() as tmp:
            root, project, env = self._prepare_sample(tmp)
            run = subprocess.run([sys.executable, "-m", "vidkit", "video-frame", project, "--at", "0.5", "1.0", "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            data = json.loads(run.stdout)
            self.assertEqual(data["command"], "video-frame")
            self.assertEqual([o["kind"] for o in data["outputs"]], ["frame", "frame"])

    def test_video_pacing_json_records_flags(self):
        """VK-100: `video-pacing --json` emits a valid JSON envelope."""
        with tempfile.TemporaryDirectory() as tmp:
            root, project, env = self._prepare_sample(tmp)
            run = subprocess.run([sys.executable, "-m", "vidkit", "video-pacing", project, "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertIn(run.returncode, (0, 1))
            data = json.loads(run.stdout)
            self.assertEqual(data["command"], "video-pacing")
            self.assertIsInstance(data["findings"], list)

    def test_video_review_json_has_rows_and_sheets(self):
        """VK-100: `video-review --json` records `rows` and `sheet` outputs."""
        with tempfile.TemporaryDirectory() as tmp:
            root, project, env = self._prepare_sample(tmp)
            subprocess.run([sys.executable, "-m", "vidkit", "video-build", project, "--quality", "preview", "--repo", str(root)], check=True, env=env, capture_output=True)
            mp4 = Path(project) / "build" / "hello-object-2026_preview.mkv"
            sheets = Path(project) / "build" / "sheets_review"
            run = subprocess.run([sys.executable, "-m", "vidkit", "video-review", str(mp4), "--out", str(sheets), "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            data = json.loads(run.stdout)
            self.assertEqual(data["command"], "video-review")
            self.assertGreater(len(data["rows"]), 0)
            self.assertTrue(any(o["kind"] == "sheet" for o in data["outputs"]))

    def test_video_cutout_json_handles_missing_or_error(self):
        """VK-100: `video-cutout --json` returns structured `error` or `CUTOUT-SKIPPED` findings."""
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            bad_img = Path(tmp) / "cmyk.jpg"
            Image.new("CMYK", (16, 16), (0, 0, 0, 0)).save(bad_img)
            out_dir = Path(tmp) / "out"
            env = dict(os.environ, PYTHONPATH=str(KIT))
            run = subprocess.run([sys.executable, "-m", "vidkit", "video-cutout", str(bad_img), "--out", str(out_dir), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(run.returncode, 1)
            data = json.loads(run.stdout)
            self.assertEqual(data["command"], "video-cutout")
            self.assertTrue(data["status"] == "error" or any(f["code"] == "CUTOUT-SKIPPED" for f in data["findings"]))

    def test_video_subtitles_json_lists_outputs_and_notes(self):
        """VK-100: `video-subtitles --force --json` records `subtitles` output."""
        with tempfile.TemporaryDirectory() as tmp:
            root, project, env = self._prepare_sample(tmp)
            run = subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", project, "--force", "--accept", "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            data = json.loads(run.stdout)
            self.assertEqual(data["command"], "video-subtitles")
            self.assertTrue(any(o["kind"] == "subtitles" for o in data["outputs"]))


class TestRecordData(unittest.TestCase):
    """VK-106 (D-191 3.2a): `record_data` adds keys to the envelope and `pointer` rides on findings."""

    def test_record_data_adds_a_key_and_refuses_the_keys_of_the_envelope(self):
        """VK-106: a result key is written; a key the envelope owns is a `ValueError`."""
        rep = JsonReporter()
        rep.record_data("frames", [{"second": 1.0}])
        self.assertEqual(rep.envelope("video-frame", 0)["frames"], [{"second": 1.0}])
        for key in JsonReporter.ENVELOPE_KEYS:
            with self.assertRaises(ValueError):
                rep.record_data(key, 1)

    def test_finding_carries_a_pointer_that_is_null_when_not_given(self):
        """VK-106: every finding has a `pointer` key."""
        rep = JsonReporter()
        rep.record_finding("X", "error", "m")
        rep.record_finding("Y", "warn", "m", pointer="scenes.json#/scenes/1")
        self.assertEqual([f["pointer"] for f in rep.envelope("c", 1)["findings"]], [None, "scenes.json#/scenes/1"])
