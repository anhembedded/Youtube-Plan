import json
import tempfile
import unittest
from pathlib import Path

from vidkit.audio import CharShareCaptionSplitter
from vidkit.core import SoundMixer, VidkitError
from vidkit.project import JsonProjectLoader
from vidkit.project.impl.hashed_voice_joiner import HashedVoiceJoiner
from vidkit.project.impl.splitter_caption_planner import SplitterCaptionPlanner


class RecordingMixer(SoundMixer):
    def __init__(self):
        self.calls = []

    def mix(self, cues, seconds, out, loudness=None):
        self.calls.append((list(cues), seconds, loudness))
        Path(out).write_bytes(b"wav")
        return Path(out)


def lines(tmp: Path):
    files = [tmp / "a.wav", tmp / "b.wav"]
    for k, f in enumerate(files):
        f.write_bytes(bytes([k]) * 10)
    return [(files[0], 0.2, 1.2, 0.0), (files[1], 2.0, 1.5, -3.0)]


class TestVoiceTrack(unittest.TestCase):
    def test_vk167_voice_track_joins_lines_at_their_start(self):
        """VK-167, D-212: every line goes on the track at its `start`, cut to its seconds and with its own gain, the track is `seconds` long and is not normalised (no loudness is given to the mixer)."""
        with tempfile.TemporaryDirectory() as tmp:
            mixer, out = RecordingMixer(), Path(tmp) / "build" / "voice.wav"
            HashedVoiceJoiner(mixer).join(lines(Path(tmp)), 6.0, out)
            cues, seconds, loudness = mixer.calls[0]
        self.assertEqual([(c.start, c.gain_db, c.clip) for c in cues], [(0.2, 0.0, (0.0, 1.2)), (2.0, -3.0, (0.0, 1.5))])
        self.assertEqual((seconds, loudness), (6.0, None))

    def test_vk167_voice_track_is_kept_while_its_lines_do_not_change(self):
        """VK-167: the track is stored with the hash of the line files, seconds and levels: the same lines mix once; a changed file, start or length mixes again."""
        with tempfile.TemporaryDirectory() as tmp:
            mixer, out, found = RecordingMixer(), Path(tmp) / "voice.wav", lines(Path(tmp))
            joiner = HashedVoiceJoiner(mixer)
            joiner.join(found, 6.0, out)
            joiner.join(found, 6.0, out)
            self.assertEqual(len(mixer.calls), 1)
            found[0][0].write_bytes(b"changed")
            joiner.join(found, 6.0, out)
            joiner.join([(found[0][0], 0.3, 1.2, 0.0), found[1]], 6.0, out)
            joiner.join([(found[0][0], 0.3, 1.2, 0.0), found[1]], 7.0, out)
            self.assertEqual(len(mixer.calls), 4)

    def test_vk167_missing_voice_file_is_an_error_with_a_fix(self):
        """VK-167, VK-42: a line whose file does not exist is a VidkitError that names the file and says how to fix it."""
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(VidkitError) as cm:
                HashedVoiceJoiner(RecordingMixer()).join([(Path(tmp) / "none.wav", 0.0, 1.0, 0.0)], 2.0, Path(tmp) / "v.wav")
        self.assertIn("none.wav", str(cm.exception))
        self.assertTrue(cm.exception.fix)


class TestCaptions(unittest.TestCase):
    def test_vk167_subtitles_come_from_line_text(self):
        """VK-167, D-212: each line's text is split into captions inside the line's own seconds (same splitter as a script): no caption crosses into the next line, every word is kept once,
        and a line with no text gives none."""
        text = "Look at the rim of this bronze disc, and count the notches around it twice."
        cues = SplitterCaptionPlanner(CharShareCaptionSplitter(30, 12, 0.8, 50)).cues([(2.0, 8.0, "Which one would you keep?"), (0.0, 1.9, text)])
        self.assertEqual([round(c.start, 3) for c in cues][0], 0.0)
        first = [c for c in cues if c.end <= 1.9 + 1e-6]
        self.assertGreaterEqual(len(first), 2)
        self.assertEqual(" ".join(c.text for c in first).split(), text.split())
        self.assertEqual(min(c.start for c in cues if c.start >= 1.9), 2.0)
        self.assertAlmostEqual(max(c.end for c in cues), 8.0, places=3)
        self.assertEqual(SplitterCaptionPlanner(CharShareCaptionSplitter()).cues([]), [])


class TestTimelineLoader(unittest.TestCase):
    def project(self, tmp: Path, inputs: dict) -> Path:
        folder = tmp / "produce" / "VP-001_t"
        folder.mkdir(parents=True)
        (folder / "project.json").write_text(json.dumps({"id": "VP-001", "name": "t", "niche": "N", "lang": "en", "composition": {"width": 90, "height": 160, "fps": 10}, "inputs": inputs,
                                                         "output": "build"}), encoding="utf-8")
        return folder

    def test_vk168_timeline_requires_register(self):
        """VK-168, VK-20: a project with `inputs.timeline` needs `inputs.register` and says so with a fix; it needs no script, voice or subtitles, and its voice and subtitles are files under `build/`."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            base = {"timeline": "timeline.json", "images": "images", "sounds": "sounds"}
            with self.assertRaises(VidkitError) as cm:
                JsonProjectLoader(tmp).load(self.project(tmp, base))
            self.assertIn("register", cm.exception.fix)
            (tmp / "produce" / "VP-001_t" / "project.json").write_text(json.dumps({"id": "VP-001", "name": "t", "niche": "N", "lang": "en", "composition": {"width": 90, "height": 160, "fps": 10},
                                                                                   "inputs": {**base, "register": "script.md"}, "output": "build"}), encoding="utf-8")
            loaded = JsonProjectLoader(tmp).load(tmp / "produce" / "VP-001_t")
        self.assertTrue(loaded.timeline)
        self.assertEqual((loaded.script.name, loaded.voice.parts[-2:], loaded.subtitles.parts[-2:]), ("timeline.json", ("build", "timeline_voice.wav"), ("build", "timeline_subtitles.srt")))
        self.assertEqual(loaded.register.name, "script.md")

    def test_vk168_old_project_is_not_a_timeline_project(self):
        """VK-168: a project with script, voice and subtitles loads as before and is not a timeline project."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = self.project(tmp, {"script": "s.md", "voice": "v.mp3", "subtitles": "s.srt", "images": "images", "sounds": "sounds"})
            self.assertFalse(JsonProjectLoader(tmp).load(folder).timeline)


if __name__ == "__main__":
    unittest.main()
