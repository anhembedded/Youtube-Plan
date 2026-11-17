import dataclasses
import tempfile
import unittest
from pathlib import Path

from tests.module.project.test_video_builder import FakeLevels, builder, make_project, scenes_file
from vidkit.project import NichePack


class TestSoundStandardOfTheNiche(unittest.TestCase):
    """The test project: voice mean -20 dB, music files mean -17 dB, the sound effect file mean -30 dB with an offset of -12 dB (so -2 dB at its own level)."""

    def build(self, pack: NichePack):
        with tempfile.TemporaryDirectory() as tmp:
            data = scenes_file()
            data["sound_levels"] = {"SFX-01": [-12, -30]}
            data["scenes"][0]["sfx"] = [{"id": "SFX-01", "at": 0.5}]
            data["scenes"][0]["music"] = {"id": "BGM-09"}
            project = make_project(Path(tmp), data)
            folder = Path(tmp) / "music"
            folder.mkdir()
            (folder / "BGM-09_tense.mp3").write_bytes(b"x")
            project = dataclasses.replace(project, music_dir=folder)
            b = builder()
            b._pack = pack
            b._meter = FakeLevels({"v.mp3": -20.0, "BGM-09_tense.mp3": -17.0})
            cues = b.build(project).cues
            return {c.path.name.split("_")[0]: c.gain_db for c in cues if c.path.name.startswith(("BGM", "SFX"))}

    def test_the_pack_sets_the_default_music_level_and_the_sound_effect_gain(self):
        """VK-78 (D-134): with `bed_default_db` 18 a scene music without `below_db` sits 18 dB under the voice (-20 - 18 + 17 = -21 dB); `sfx_gain_db` 6 adds 6 dB to every sound
        effect (-20 - 12 + 30 = -2 dB plus 6 dB, so the cue is 6 dB higher than with 0)."""
        base = self.build(NichePack("N", bed_below_db=(18.0, 26.0), bed_default_db=18.0))
        loud = self.build(NichePack("N", bed_below_db=(18.0, 26.0), bed_default_db=18.0, sfx_gain_db=6.0))
        self.assertEqual(base["BGM-09"], -21.0)
        self.assertEqual(loud["SFX-01"] - base["SFX-01"], 6.0)

    def test_without_the_pack_values_nothing_changes(self):
        """VK-78: the defaults (28 dB under the voice, no extra gain) are those the kit had before D-134."""
        got = self.build(NichePack("N"))
        self.assertEqual(got["BGM-09"], -31.0)
        self.assertEqual(got["SFX-01"], -2.0)
