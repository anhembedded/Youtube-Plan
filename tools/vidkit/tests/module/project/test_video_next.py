import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.project import main

SCRIPT = "## 2. Scenes\n| SC-1 | 0 | First line is here. |\n| SC-2 | 1 | Second line is here. |\n\n## 7. Asset register\n| VA-01 | dropped, not used | none | In-house |\n"


def make(tmp: Path) -> Path:
    """An empty project of the niche N: only `project.json` and the pack exist."""
    video = tmp / "Docs" / "Niches" / "N_test" / "Videos" / "v"
    folder = video / "produce" / "VP-001_en"
    folder.mkdir(parents=True)
    (tmp / "Docs" / "Niches" / "N_test" / "pack.json").write_text('{"schema": 1}', encoding="utf-8")
    (folder / "project.json").write_text(json.dumps({"schema": 1, "id": "VP-001", "name": "v", "niche": "N", "lang": "en", "composition": {"width": 90, "height": 160, "fps": 10},
        "inputs": {"script": "../../script.md", "voice": "../../clips/voice.wav", "subtitles": "../../clips/v.srt", "images": "../../images", "sounds": "../../sounds"},
        "output": "build"}), encoding="utf-8")
    return folder


def ask(tmp: Path, folder: Path):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(["video-next", str(folder), "--repo", str(tmp)])
    return code, out.getvalue(), err.getvalue()


class TestVideoNext(unittest.TestCase):
    def test_each_stage_names_one_step_in_order(self):
        """VK-55: the command names the first unfinished stage (script, scene file, voice, subtitles, inputs, build, review) and, when a tool does it, the command to run;
        it changes no file."""
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t)
            folder = make(tmp)
            video = folder.parent.parent
            self.assertIn("script", ask(tmp, folder)[1].splitlines()[0])
            (video / "script.md").write_text(SCRIPT, encoding="utf-8")
            self.assertIn(": scenes", ask(tmp, folder)[1])
            (folder / "scenes.json").write_text("{}", encoding="utf-8")
            code, out, _ = ask(tmp, folder)
            self.assertIn(": voice", out)
            self.assertIn("missing: SC-1, SC-2", out)
            self.assertNotIn("RUN:", out)
            (video / "clips").mkdir()
            (video / "clips" / "SC-1.mp3").write_bytes(b"x")
            (video / "clips" / "SC-2.wav").write_bytes(b"x")
            self.assertIn("RUN:  vidkit video-join-voice", ask(tmp, folder)[1])
            (video / "clips" / "voice.wav").write_bytes(b"x")
            self.assertIn("RUN:  vidkit video-subtitles", ask(tmp, folder)[1])
            (video / "clips" / "v.srt").write_text("1\n00:00:00,000 --> 00:00:01,000\nHi\n", encoding="utf-8")
            self.assertIn(": inputs", ask(tmp, folder)[1])
            (video / "images").mkdir()
            (video / "sounds").mkdir()
            code, out, _ = ask(tmp, folder)
            self.assertEqual((code, "RUN:  vidkit video-make" in out, "not built" in out), (0, True, True))
            manifest = folder / "build-manifest.json"
            manifest.write_text(json.dumps({"schema": 1, "inputs": {}, "checks": {"flag": [], "review": ["AU-4", "TX-1"]}}), encoding="utf-8")
            out = ask(tmp, folder)[1]
            self.assertIn(": review", out)
            self.assertIn("AU-4, TX-1", out)
            self.assertNotIn("RUN:", out)

    def test_a_video_folder_lists_every_project_and_a_missing_project_is_an_error(self):
        """VK-55: given a video folder the command describes each `VP-*` project; a folder with no project is exit code 1 with a fix."""
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t)
            folder = make(tmp)
            code, out, _ = ask(tmp, folder.parent.parent)
            self.assertEqual((code, out.count("VP-001")), (0, 1))
            empty = tmp / "Docs" / "Niches" / "N_test" / "Videos" / "empty"
            empty.mkdir()
            code, _, err = ask(tmp, empty)
            self.assertEqual(code, 1)
            self.assertIn("video-new", err)


if __name__ == "__main__":
    unittest.main()
