import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import DeliveryPlan, MediaFacts
from vidkit.project import Clock, JsonBuildManifest, VideoProject
from vidkit.qa import CheckRow, Levels


class FixedClock(Clock):
    def now_iso(self):
        return "2026-11-12T10:00:00Z"


def make(tmp: Path):
    """A repository with one video: its inputs, a project folder and a rendered file."""
    repo = tmp / "repo"
    video = repo / "Docs" / "Videos" / "v"
    (video / "produce" / "VP-001_en").mkdir(parents=True)
    (video / "script.md").write_bytes(b"line one\nline two\n")
    (video / "voice.mp3").write_bytes(b"voice bytes")
    (video / "subs.srt").write_bytes(b"1\n00:00:00,000 --> 00:00:01,000\nhi\n")
    folder = video / "produce" / "VP-001_en"
    (folder / "scenes.json").write_text("{}", encoding="utf-8")
    (folder / "project.json").write_text("{}", encoding="utf-8")
    (folder / "out.mp4").write_bytes(b"x" * 1000)
    project = VideoProject("VP-001", "v", "N", "en", 90, 160, 10, folder, video / "script.md", video / "voice.mp3", video / "subs.srt", video / "images", video / "sounds",
                           None, folder / "build")
    return repo, folder, project


CLEAN = [CheckRow("AU-4", "x", "y", "REVIEW"), CheckRow("AU-1", "x", "y", "PASS")]
FLAGGED = CLEAN + [CheckRow("VI-1", "x", "y", "FLAG")]


def write(manifest, project, folder, rows=CLEAN):
    return manifest.write(project, folder / "out.mp4", MediaFacts(90, 160, 10.0, 5.0, 1, 1), Levels(-14.0, 3.0, -1.4), rows)


class TestBuildManifest(unittest.TestCase):
    def test_the_output_names_its_container_and_how_the_subtitles_are_delivered(self):
        """VK-105: with a plan and a file, without a file, and the old form without a plan, which is still read."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            manifest = JsonBuildManifest(repo, FixedClock())
            facts = MediaFacts(90, 160, 10.0, 5.0, 1, 1, "matroska,webm")
            srt = folder / "v.srt"
            srt.write_bytes(b"1\n")
            plan = DeliveryPlan(True, False, True, "eng", "English")
            doc = json.loads(manifest.write(project, folder / "out.mp4", facts, Levels(-14.0, 3.0, -1.4), CLEAN, delivery=plan, srt=srt).read_text(encoding="utf-8"))
            sub = doc["output"]["subtitle"]
            self.assertEqual((doc["schema"], doc["output"]["container"]), (1, "matroska,webm"))
            self.assertEqual((sub["speech"], sub["burned"], sub["default"], sub["language"], sub["srt_file"], len(sub["srt_sha256_12"])), (True, False, True, "eng", "v.srt", 12))
            silent = DeliveryPlan(False, False, False, "", "")
            doc = json.loads(manifest.write(project, folder / "out.mp4", facts, Levels(-14.0, 3.0, -1.4), CLEAN, delivery=silent).read_text(encoding="utf-8"))
            self.assertEqual((doc["output"]["subtitle"]["srt_file"], doc["output"]["subtitle"]["srt_sha256_12"]), (None, None))
            old = json.loads(write(manifest, project, folder).read_text(encoding="utf-8"))
            self.assertNotIn("subtitle", old["output"])
            self.assertEqual(manifest.check(project), [])

    def test_the_manifest_records_inputs_and_output_with_slashes_and_the_checks_that_were_not_pass(self):
        """VK-31: schema 1, the time of the clock, the project, every input by its path from the repository root written with `/` and a 12-character hash, the output's
        size, length, loudness and peak, and the ids of the FLAG and REVIEW rows only."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            path = write(JsonBuildManifest(repo, FixedClock()), project, folder, FLAGGED)
            doc = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual((doc["schema"], doc["built_at"], doc["project"]), (1, "2026-11-12T10:00:00Z", "VP-001"))
        self.assertEqual(doc["inputs"]["script"]["file"], "Docs/Videos/v/script.md")
        self.assertEqual(set(doc["inputs"]), {"script", "voice", "subtitles", "scenes", "project"})
        self.assertTrue(all(len(v["sha256_12"]) == 12 and "\\" not in v["file"] for v in doc["inputs"].values()))
        self.assertEqual((doc["output"]["size_bytes"], doc["output"]["duration_s"], doc["output"]["integrated_lufs"], doc["output"]["true_peak_db"]), (1000, 5.0, -14.0, -1.4))
        self.assertEqual(doc["checks"], {"flag": ["VI-1"], "review": ["AU-4"]})
        import hashlib
        self.assertEqual(doc["output"]["sha256_12"], hashlib.sha256(b"x" * 1000).hexdigest()[:12])

    def test_a_fresh_manifest_is_clean_and_a_changed_input_is_stale_naming_it(self):
        """VK-31: right after the build there is no finding; after the voice, the subtitles, the script, the scene file or the project file changes, there is one finding
        for each, naming the input; no manifest means no finding."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            manifest = JsonBuildManifest(repo, FixedClock())
            self.assertEqual(manifest.check(project), [])
            write(manifest, project, folder)
            self.assertEqual(manifest.check(project), [])
            for path, name in ((project.voice, "voice"), (project.subtitles, "subtitles"), (project.script, "script"), (folder / "scenes.json", "scenes"), (folder / "project.json", "project")):
                original = path.read_bytes()
                path.write_bytes(original + b" changed")
                found = manifest.check(project)
                self.assertEqual([f.code for f in found], ["MANIFEST-STALE"], name)
                self.assertIn(name, found[0].message)
                path.write_bytes(original)
            self.assertEqual(manifest.check(project), [])

    def test_windows_line_ends_in_a_text_input_do_not_make_it_stale_but_a_binary_change_does(self):
        """VK-31: a checkout that turns the script's `\\n` into `\\r\\n` is the same text; the same bytes changed in the voice (a binary file) are not."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            manifest = JsonBuildManifest(repo, FixedClock())
            write(manifest, project, folder)
            project.script.write_bytes(project.script.read_bytes().replace(b"\n", b"\r\n"))
            self.assertEqual(manifest.check(project), [])
            project.voice.write_bytes(project.voice.read_bytes().replace(b" ", b"\r\n"))
            self.assertEqual(len(manifest.check(project)), 1)

    def test_a_manifest_written_on_windows_with_backslashes_reads_the_same(self):
        """VK-31: the paths of a manifest written with `\\` are read as `/`: the check works and a missing input is reported with `/` in the message."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            manifest = JsonBuildManifest(repo, FixedClock())
            path = write(manifest, project, folder)
            doc = json.loads(path.read_text(encoding="utf-8"))
            for entry in doc["inputs"].values():
                entry["file"] = entry["file"].replace("/", "\\")
            path.write_text(json.dumps(doc), encoding="utf-8")
            self.assertEqual(manifest.check(project), [])
            project.voice.unlink()
            found = manifest.check(project)
            self.assertIn("Docs/Videos/v/voice.mp3", found[0].message)
            self.assertNotIn("\\", found[0].message)

    def test_a_newer_schema_a_broken_file_and_a_missing_schema_are_findings_not_crashes(self):
        """VK-31: schema 2 (a newer tool wrote it), text that is not JSON, and JSON with no `schema` or `inputs` each give one finding that names the file."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            manifest = JsonBuildManifest(repo, FixedClock())
            path = write(manifest, project, folder)
            doc = json.loads(path.read_text(encoding="utf-8"))
            for text, code in ((json.dumps({**doc, "schema": 2}), "MANIFEST-SCHEMA"), ("{ not json", "MANIFEST-INVALID"), ("{}", "MANIFEST-INVALID"),
                               (json.dumps({"schema": "one", "inputs": {}}), "MANIFEST-SCHEMA"), (json.dumps({"schema": 1, "inputs": []}), "MANIFEST-INVALID"),
                               (json.dumps({"schema": 1, "inputs": {"voice": "abc"}}), "MANIFEST-INVALID")):
                path.write_text(text, encoding="utf-8")
                found = manifest.check(project)
                self.assertEqual([f.code for f in found], [code], text)
                self.assertIn("build-manifest.json", found[0].file)


class TestManifestEdges(unittest.TestCase):
    def test_an_input_that_is_missing_when_writing_or_outside_the_repository_is_an_error_naming_it(self):
        """VK-31 (review of U): a manifest is not written without its voice (it would never go stale when a voice appears), nor from an input outside the repository (it
        would hold a path of this machine); a missing video is a VidkitError with a fix."""
        from vidkit.core import VidkitError
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            manifest = JsonBuildManifest(repo, FixedClock())
            outside = Path(tmp) / "elsewhere.mp3"
            outside.write_bytes(b"v")
            from dataclasses import replace
            with self.assertRaises(VidkitError) as cm:
                write(manifest, replace(project, voice=outside), folder)
            self.assertIn("elsewhere.mp3", str(cm.exception))
            project.voice.unlink()
            with self.assertRaises(VidkitError) as cm:
                write(manifest, project, folder)
            self.assertIn("voice", str(cm.exception))
            project.voice.write_bytes(b"v")
            with self.assertRaises(VidkitError):
                manifest.write(project, folder / "none.mp4", MediaFacts(90, 160, 10.0, 5.0, 1, 1), Levels(-14.0, 3.0, -1.4), [])

    def test_an_input_that_has_gone_since_the_build_is_stale(self):
        """VK-31: the subtitles deleted after the build give a MANIFEST-STALE that says the subtitles are missing."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make(Path(tmp))
            manifest = JsonBuildManifest(repo, FixedClock())
            write(manifest, project, folder)
            project.subtitles.unlink()
            found = manifest.check(project)
            self.assertEqual([f.code for f in found], ["MANIFEST-STALE"])
            self.assertIn("subtitles", found[0].message)
            self.assertIn("missing", found[0].message)
