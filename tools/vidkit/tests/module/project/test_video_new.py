import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.project import FileProjectScaffolder, JsonProjectLoader, ScaffoldRequest, main

INDEX = "# Videos\n\n| ID | Video | Bản | Thư mục dự án | Trạng thái |\n| :--- | :--- | :--- | :--- | :--- |\n| VP-001 | `a-2026` | en | [`a-2026/produce/VP-001_en/`](a-2026/produce/VP-001_en/README.md) | built |\n"


def repo(tmp: Path, existing=("VP-001_en", "VP-007_vi", "VP-901_en")) -> Path:
    """A repository with a niche, two videos, some existing projects (and a sample number) and the index of the niche."""
    videos = tmp / "Docs" / "Niches" / "NX_Test" / "Videos"
    for name in ("a-2026", "b-2026"):
        (videos / name).mkdir(parents=True)
    for p in existing:
        (videos / "a-2026" / "produce" / p).mkdir(parents=True)
    (videos / "README.md").write_text(INDEX, encoding="utf-8")
    return tmp


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(list(argv))
    return code, out.getvalue(), err.getvalue()


class TestScaffolder(unittest.TestCase):
    def test_the_next_free_number_is_used_and_sample_numbers_are_left_out(self):
        """VK-53: with VP-001 and VP-007 in the repository (and a sample VP-901) the new project is VP-008; an empty repository starts at VP-001."""
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(Path(tmp))
            video = root / "Docs" / "Niches" / "NX_Test" / "Videos" / "b-2026"
            made = FileProjectScaffolder(root).create(ScaffoldRequest(video, "en", "", 1080, 1920, 30))
            self.assertEqual(made[0].parent.name, "VP-008_en")
            self.assertEqual(FileProjectScaffolder(Path(tmp) / "nowhere").next_number(), 1)

    def test_the_files_name_the_conventional_inputs_the_niche_and_the_language_and_load_back(self):
        """VK-53: `project.json` has the id, the name of the video (with `-vi` for another language), the niche read from the path, the frame, inputs by convention from the project
        folder with `/`, and loads through the real loader; `scenes.json` is a skeleton with the language; the README exists."""
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(Path(tmp))
            video = root / "Docs" / "Niches" / "NX_Test" / "Videos" / "b-2026"
            (video / "vi").mkdir()
            (video / "vi" / "script.md").write_text("x", encoding="utf-8")
            made = FileProjectScaffolder(root).create(ScaffoldRequest(video, "vi", "", 540, 960, 15))
            doc = json.loads(made[0].read_text(encoding="utf-8"))
            self.assertEqual((doc["id"], doc["name"], doc["niche"], doc["lang"], doc["composition"]), ("VP-008", "b-2026-vi", "NX", "vi", {"width": 540, "height": 960, "fps": 15}))
            self.assertEqual(doc["inputs"]["script"], "../../vi/script.md")
            self.assertEqual(doc["inputs"]["voice"], "../../vi/clips/voice_vi.mp3")
            self.assertEqual(doc["inputs"]["sounds"], "repo:Docs/Resources/Audio/SFX")
            project = JsonProjectLoader(root).load(made[0].parent)
            self.assertEqual((project.id, project.width, project.lang), ("VP-008", 540, "vi"))
            self.assertEqual(json.loads((made[0].parent / "scenes.json").read_text(encoding="utf-8"))["lang"], "vi")
            self.assertTrue((made[0].parent / "README.md").is_file())

    def test_the_row_is_added_after_the_last_project_row_of_the_index(self):
        """VK-53: the niche's `Videos/README.md` gets one new row after the last project row, with the id, the video, the language and a link; a niche with no table is left alone."""
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(Path(tmp))
            video = root / "Docs" / "Niches" / "NX_Test" / "Videos" / "b-2026"
            FileProjectScaffolder(root).create(ScaffoldRequest(video, "en", "", 1080, 1920, 30))
            lines = (video.parent / "README.md").read_text(encoding="utf-8").split("\n")
            rows = [l for l in lines if l.startswith("| VP-")]
            self.assertEqual(len(rows), 2)
            self.assertTrue(rows[1].startswith("| VP-008 | `b-2026` | en | [`b-2026/produce/VP-008_en/`]"))
            (video.parent / "README.md").write_text("# no table\n", encoding="utf-8")
            FileProjectScaffolder(root).create(ScaffoldRequest(video, "vi", "", 1080, 1920, 30))
            self.assertEqual((video.parent / "README.md").read_text(encoding="utf-8"), "# no table\n")

    def test_a_second_language_shares_the_scenes_of_the_first_and_makes_no_scene_file(self):
        """VK-53 (VK-38): with `scenes_from` the new project names the other project's `scenes.json` in `inputs.scenes` and has no `scenes.json` of its own; a folder with no
        scene file is refused."""
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(Path(tmp))
            video = root / "Docs" / "Niches" / "NX_Test" / "Videos" / "b-2026"
            first = FileProjectScaffolder(root).create(ScaffoldRequest(video, "en", "", 1080, 1920, 30))[0].parent
            second = FileProjectScaffolder(root).create(ScaffoldRequest(video, "vi", "", 1080, 1920, 30, scenes_from=first))[0].parent
            self.assertEqual(json.loads((second / "project.json").read_text(encoding="utf-8"))["inputs"]["scenes"], f"../{first.name}/scenes.json")
            self.assertFalse((second / "scenes.json").exists())
            with self.assertRaises(VidkitError):
                FileProjectScaffolder(root).create(ScaffoldRequest(video, "fr", "", 1080, 1920, 30, scenes_from=video))

    def test_a_missing_video_folder_and_an_unknown_niche_are_errors_with_a_fix(self):
        """VK-53: a video folder that does not exist, and a folder outside `Docs/Niches` with no `--niche` are VidkitErrors that name the path and say how to fix it."""
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(Path(tmp))
            video = root / "Docs" / "Niches" / "NX_Test" / "Videos" / "b-2026"
            for request in (ScaffoldRequest(video.parent / "none", "en", "", 1080, 1920, 30), ScaffoldRequest(root, "en", "", 1080, 1920, 30)):
                with self.assertRaises(VidkitError) as cm:
                    FileProjectScaffolder(root).create(request)
                self.assertIn("fix:", str(cm.exception))


class TestVideoNewCommand(unittest.TestCase):
    def test_the_command_makes_a_project_that_video_check_reads_and_reports_the_missing_inputs(self):
        """VK-53: `video-new` prints the files made and the next step and exits 0; `video-check` on the project then reports the inputs not yet written (exit 1) and names no
        other problem; a bad size is an error (exit 1)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(Path(tmp))
            (root / "Docs" / "Niches" / "NX_Test" / "pack.json").write_text('{"schema": 1}', encoding="utf-8")
            video = root / "Docs" / "Niches" / "NX_Test" / "Videos" / "b-2026"
            code, out, _ = run("video-new", str(video), "--repo", str(root))
            self.assertEqual(code, 0)
            self.assertIn("project.json", out)
            self.assertIn("next:", out)
            project = video / "produce" / "VP-008_en"
            code, out, _ = run("video-check", str(project), "--repo", str(root))
            self.assertEqual(code, 1)
            self.assertIn("PROJECT-INPUT", out)
            self.assertNotIn("NICHE-PACK", out)
            self.assertEqual(run("video-new", str(video), "--lang", "vi", "--size", "wide", "--repo", str(root))[0], 1)
