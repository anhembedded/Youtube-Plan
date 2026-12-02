import json
import tempfile
import unittest
from pathlib import Path

from vidkit.assets import MarkdownAssetRegister
from vidkit.core import VidkitError
from vidkit.project import FileProjectChecker, JsonProjectLoader, main

SCRIPT = "## 7. Asset register\n| VA-01 | `images/VA-01_a.jpg` | Museum | Public Domain |\n"


def make(tmp: Path, project=None, files=("script.md", "voice.mp3", "subs.srt", "images/VA-01_a.jpg", "sounds/x.mp3"), folder="VP-001_en") -> Path:
    """A video folder with its inputs and one project folder `produce/<folder>/`; returns the project folder."""
    video = tmp / "video"
    for f in files:
        (video / f).parent.mkdir(parents=True, exist_ok=True)
        (video / f).write_text(SCRIPT if f == "script.md" else "x", encoding="utf-8")
    base = {"schema": 1, "id": "VP-001", "name": "v", "niche": "N", "lang": "en", "composition": {"width": 1080, "height": 1920, "fps": 30},
            "inputs": {"script": "../../script.md", "voice": "../../voice.mp3", "subtitles": "../../subs.srt", "images": "../../images", "sounds": "repo:shared/sounds"},
            "output": "build"}
    project_folder = video / "produce" / folder
    project_folder.mkdir(parents=True, exist_ok=True)
    (project_folder / "project.json").write_text(json.dumps(project or base), encoding="utf-8")
    (tmp / "shared" / "sounds").mkdir(parents=True, exist_ok=True)
    (tmp / "Docs" / "Niches" / "N_test").mkdir(parents=True, exist_ok=True)
    (tmp / "Docs" / "Niches" / "N_test" / "pack.json").write_text('{"schema": 1}', encoding="utf-8")
    return project_folder


class TestLoader(unittest.TestCase):
    def test_paths_are_resolved_against_the_file_and_the_repo_root(self):
        """VK-52: a path is relative to the project file; `repo:` is relative to the repository root; the output is a path too."""
        with tempfile.TemporaryDirectory() as tmp:
            video = make(Path(tmp))
            p = JsonProjectLoader(Path(tmp)).load(video)
            self.assertEqual((p.script, p.sounds, p.output), ((video.parents[1] / "script.md").resolve(), Path(tmp) / "shared/sounds", (video / "build").resolve()))
            self.assertEqual((p.id, p.width, p.height, p.fps, p.lang, p.legacy_segments, p.register), ("VP-001", 1080, 1920, 30, "en", None, None))

    def test_a_missing_or_incomplete_project_file_is_an_error_naming_the_file_and_the_field(self):
        """A video with no project, invalid JSON, or a missing field gives a VidkitError that names the file and says what to add."""
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(VidkitError) as cm:
                JsonProjectLoader(Path(tmp)).load(Path(tmp) / "none")
            self.assertIn("project.json", str(cm.exception))
            video = make(Path(tmp), project={"schema": 1, "id": "VP-001", "name": "v"})
            with self.assertRaises(VidkitError) as cm:
                JsonProjectLoader(Path(tmp)).load(video)
            self.assertIn("`niche`", str(cm.exception))
            (video / "project.json").write_text("{not json", encoding="utf-8")
            with self.assertRaises(VidkitError):
                JsonProjectLoader(Path(tmp)).load(video)


class TestChecker(unittest.TestCase):
    def check(self, tmp: Path, video: Path):
        return FileProjectChecker(MarkdownAssetRegister()).check(JsonProjectLoader(tmp).load(video))

    def test_a_square_frame_or_an_unknown_language_with_speech_is_a_delivery_finding(self):
        """VK-104: `video-check` reports it; without speech the language does not matter; `delivery.speech` must be true or false."""
        with tempfile.TemporaryDirectory() as tmp:
            folder = make(Path(tmp))
            file = folder / "project.json"
            base = json.loads(file.read_text(encoding="utf-8"))
            cases = (({"composition": {"width": 90, "height": 90, "fps": 30}}, True), ({"lang": "fr"}, True), ({"lang": "fr", "delivery": {"speech": False}}, False))
            for change, found in cases:
                file.write_text(json.dumps({**base, **change}), encoding="utf-8")
                self.assertEqual("PROJECT-DELIVERY" in [f.code for f in self.check(Path(tmp), folder)], found, change)
            for bad in ({"speech": "no"}, [], {"speech": 0}):
                file.write_text(json.dumps({**base, "delivery": bad}), encoding="utf-8")
                with self.assertRaises(VidkitError):
                    JsonProjectLoader(Path(tmp)).load(folder)

    def test_a_complete_project_has_no_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.check(Path(tmp), make(Path(tmp))), [])

    def test_a_missing_input_and_an_asset_missing_on_disk_are_reported(self):
        """The voice file is missing and the register names a picture that is not there: two findings, each with its code."""
        with tempfile.TemporaryDirectory() as tmp:
            video = make(Path(tmp), files=("script.md", "subs.srt", "images/other.jpg", "sounds/x.mp3"))
            found = self.check(Path(tmp), video)
        self.assertEqual(sorted(f.code for f in found), ["PROJECT-ASSET", "PROJECT-INPUT"])
        self.assertTrue(any("voice" in f.message for f in found))

    def test_the_register_may_live_in_another_file(self):
        """A translation shares its pictures with the original: `register` points at the original script and the check passes."""
        with tempfile.TemporaryDirectory() as tmp:
            video = make(Path(tmp))
            (video.parents[1] / "other.md").write_text("no register here", encoding="utf-8")
            data = json.loads((video / "project.json").read_text())
            data["inputs"].update(script="../../other.md", register="../../script.md")
            (video / "project.json").write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(self.check(Path(tmp), video), [])

    def test_vk_20_the_script_may_live_in_the_project_folder_with_its_register(self):
        """VK-20: a script kept in `produce/VP-nnn/` names its pictures as `../../images/...`; the video folder is two levels up from the project folder, so the check passes (gulf-of-tonkin-1964, 2026-11-19)."""
        with tempfile.TemporaryDirectory() as tmp:
            video = make(Path(tmp))
            (video / "script.md").write_text(SCRIPT.replace("images/VA-01_a.jpg", "../../images/VA-01_a.jpg"), encoding="utf-8")
            data = json.loads((video / "project.json").read_text())
            data["inputs"]["script"] = "script.md"
            (video / "project.json").write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(self.check(Path(tmp), video), [])

    def test_the_video_check_command_returns_the_exit_code(self):
        """VK-52: `video-check` prints and returns 0 for a complete project and 1 when an input is missing or the project is absent."""
        with tempfile.TemporaryDirectory() as tmp:
            video = make(Path(tmp))
            (Path(tmp) / ".git").mkdir()
            self.assertEqual(main(["video-check", str(video), "--repo", tmp]), 0)
            (video.parents[1] / "voice.mp3").unlink()
            self.assertEqual(main(["video-check", str(video), "--repo", tmp]), 1)
            self.assertEqual(main(["video-check", str(video.parents[1]), "--repo", tmp]), 1)       # the video folder: its projects are all checked
            self.assertEqual(main(["video-check", str(Path(tmp) / "nowhere"), "--repo", tmp]), 1)


class TestNumberedProjects(unittest.TestCase):
    def test_the_id_must_look_like_vp_nnn_and_start_the_folder_name(self):
        """VK-52, D-080: a folder name that does not start with the project's id, or an id that is not VP-nnn, is an error that names the file."""
        with tempfile.TemporaryDirectory() as tmp:
            wrong_folder = make(Path(tmp), folder="VP-009_en")
            with self.assertRaises(VidkitError) as cm:
                JsonProjectLoader(Path(tmp)).load(wrong_folder)
            self.assertIn("start the folder name", str(cm.exception))
            bad_id = make(Path(tmp), folder="X-1_en", project={"schema": 1, "id": "X-1", "name": "v", "niche": "N", "lang": "en",
                                                               "composition": {"width": 2, "height": 2, "fps": 1}, "inputs": {}, "output": "b"})
            with self.assertRaises(VidkitError):
                JsonProjectLoader(Path(tmp)).load(bad_id)

    def test_a_video_folder_lists_its_projects_in_id_order(self):
        """VK-52: `find` returns the `VP-*` folders of `produce`, sorted; a folder without project.json and a file are not projects."""
        with tempfile.TemporaryDirectory() as tmp:
            first = make(Path(tmp), folder="VP-002_vi")
            make(Path(tmp), folder="VP-001_en")
            (first.parent / "VP-003_draft").mkdir()
            (first.parent / "notes.md").write_text("x", encoding="utf-8")
            found = JsonProjectLoader(Path(tmp)).find(first.parents[1])
        self.assertEqual([f.name for f in found], ["VP-001_en", "VP-002_vi"])


class TestVideoCheckManifest(unittest.TestCase):
    def test_video_check_reports_a_manifest_that_no_longer_matches_the_inputs(self):
        """VK-31: `video-check` on a project with a manifest is clean until the voice changes, then reports MANIFEST-STALE and exits 1; with no manifest it is unchanged."""
        import contextlib
        import io
        from vidkit.core import MediaFacts
        from vidkit.project import Clock, JsonBuildManifest
        from vidkit.qa import Levels

        class Now(Clock):
            def now_iso(self):
                return "2026-11-12T00:00:00Z"
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = make(tmp)
            project = JsonProjectLoader(tmp).load(folder)
            (folder / "out.mp4").write_bytes(b"x")
            (folder / "scenes.json").write_text("{}", encoding="utf-8")
            JsonBuildManifest(tmp, Now()).write(project, folder / "out.mp4", MediaFacts(90, 160, 10.0, 1.0, 1, 1), Levels(-14.0, 1.0, -2.0), [])
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main(["video-check", str(folder), "--repo", str(tmp)]), 0)
            project.voice.write_text("changed voice", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main(["video-check", str(folder), "--repo", str(tmp)]), 1)
            self.assertIn("MANIFEST-STALE", out.getvalue())


class TestVideoCheckPack(unittest.TestCase):
    def test_a_project_whose_niche_pack_is_broken_or_missing_fails_the_check(self):
        """VK-36 (review of V): `video-check` on a project whose pack has a typo or is missing reports NICHE-PACK as an error and exits 1 (it was a warning that let a broken
        pack through, and the asset check then ran with the template defaults)."""
        import contextlib
        import io
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = make(tmp)
            pack = tmp / "Docs" / "Niches" / "N_test" / "pack.json"
            for text in ('{"schema": 1, "lnt": {}}', None):
                if text is None:
                    pack.unlink()
                else:
                    pack.write_text(text, encoding="utf-8")
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    code = main(["video-check", str(folder), "--repo", str(tmp)])
                self.assertEqual(code, 1, text)
                self.assertIn("NICHE-PACK", out.getvalue())
