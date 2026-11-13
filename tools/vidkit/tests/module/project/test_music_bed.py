import dataclasses
import json
import tempfile
import unittest
from pathlib import Path

from tests.module.project.test_video_builder import FakeLevels, builder, make_project, scenes_file
from vidkit.core import VidkitError


class TestMusicBed(unittest.TestCase):
    def build(self, data, with_music=True, **kw):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(Path(tmp), data)
            music = Path(tmp) / "bed.mp3"
            music.write_bytes(b"x")
            if with_music:
                project = dataclasses.replace(project, music=music)
            b = builder()
            b._meter = FakeLevels({"bed.mp3": -17.0, "v.mp3": -20.0})
            return b.build(project)

    def test_a_project_with_music_gets_a_looped_bed_under_the_voice(self):
        """VK-57 (owner, 2026-11-13: the video had no background sound): `inputs.music` adds one looped cue from 0 s whose gain is the voice's mean level (-20) minus 28 dB minus
        the file's own mean (-17) = -31 dB; `music_below_db` in the scene file moves it; a project with no music has none."""
        cue = self.build(scenes_file())
        bed = [c for c in cue.cues if c.loop]
        self.assertEqual([(c.start, c.gain_db) for c in bed], [(0.0, -31.0)])
        data = scenes_file()
        data["music_below_db"] = 27.0
        self.assertEqual([c.gain_db for c in self.build(data).cues if c.loop], [-30.0])
        self.assertEqual([c for c in self.build(scenes_file(), with_music=False).cues if c.loop], [])

    def test_a_bed_outside_the_range_of_the_niche_is_refused(self):
        """VK-57: a level outside the range the niche pack allows (CH-11: 26 to 30 dB under the voice) is an error that names the range."""
        data = scenes_file()
        data["music_below_db"] = 10.0
        with self.assertRaises(VidkitError) as cm:
            self.build(data)
        self.assertIn("26", str(cm.exception))



class TestMusicInputs(unittest.TestCase):
    def test_the_music_file_is_an_input_of_the_manifest_and_of_the_project_check(self):
        """VK-57 (independent review, 2026-11-13: both lines could be removed and every test stayed green): a project with a music file has it among the inputs of its build
        manifest (a changed bed makes the manifest stale, naming `music`), and a music file that does not exist is a PROJECT-INPUT finding of `video-check`."""
        import dataclasses
        from tests.module.project.test_manifest import FixedClock, make as make_repo, write
        from vidkit.assets import MarkdownAssetRegister
        from vidkit.project import FileProjectChecker, JsonBuildManifest
        with tempfile.TemporaryDirectory() as tmp:
            repo, folder, project = make_repo(Path(tmp))
            bed = repo / "bed.mp3"                                             # inside the repository, as the manifest writes paths from its root
            bed.write_bytes(b"bed bytes")
            project = dataclasses.replace(project, music=bed)
            manifest = JsonBuildManifest(repo, FixedClock())
            doc = json.loads(write(manifest, project, folder).read_text(encoding="utf-8"))
            self.assertIn("music", doc["inputs"])
            self.assertEqual(manifest.check(project), [])
            bed.write_bytes(b"another bed")
            found = manifest.check(project)
            self.assertEqual([f.code for f in found], ["MANIFEST-STALE"])
            self.assertIn("music", found[0].message)
            bed.unlink()
            missing = [f for f in FileProjectChecker(MarkdownAssetRegister()).check(project) if f.code == "PROJECT-INPUT" and "music" in f.message]
            self.assertEqual(len(missing), 1)


if __name__ == "__main__":
    unittest.main()
