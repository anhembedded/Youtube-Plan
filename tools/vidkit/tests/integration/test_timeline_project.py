import contextlib
import io
import json
import math
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.project import JsonProjectLoader, main

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
VIDEO = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026"
LINES = (("L1", "Look at the rim of this bronze disc.", 0.2, 1.2), ("L2", "Beside a clay vase, the disc looks small.", 2.0, 1.5), ("L3", "Which one would you keep?", 4.0, 1.0))


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = main(list(argv))
    return code, out.getvalue()


def tone(path: Path, seconds: float, hz: float) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(b"".join(struct.pack("<h", int(9000 * math.sin(2 * math.pi * hz * n / 44100))) for n in range(int(seconds * 44100))))


def make_project(root: Path) -> Path:
    """A timeline project made at run time: two pictures drawn by the sample's `prepare.py`, three tones as spoken lines, a register, a 6 s timeline (no script, voice file or subtitle file)."""
    shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
    subprocess.run([sys.executable, str(root / "prepare.py")], check=True, env={"PYTHONPATH": str(KIT), "PATH": "/usr/bin:/bin:/usr/local/bin"}, capture_output=True)
    video = root / VIDEO
    (video / "voice").mkdir(exist_ok=True)
    rows = []
    for k, (cid, text, start, seconds) in enumerate(LINES, 20):
        tone(video / "voice" / f"VA-{k}_{cid}.wav", seconds, 330 + 110 * k)
        rows.append(f"| VA-{k} | Spoken line: `voice/VA-{k}_{cid}.wav` | synthetic tone made for this test | Public Domain (CC0) | 2026-12-04 |")
    script = video / "script.md"
    script.write_text(script.read_text(encoding="utf-8").rstrip("\n") + "\n" + "\n".join(rows) + "\n", encoding="utf-8")
    folder = video / "produce" / "VP-902_tl"
    folder.mkdir(parents=True)
    (folder / "project.json").write_text(json.dumps({"schema": 1, "id": "VP-902", "name": "timeline-demo", "niche": "DEMO", "lang": "en", "composition": {"width": 540, "height": 960, "fps": 15},
                                                     "inputs": {"timeline": "timeline.json", "register": "../../script.md", "images": "../../images", "sounds": "../../sounds"}, "output": "build"}), encoding="utf-8")
    src = "Image: drawn for this sample · Public Domain"
    clips = [{"id": "V1", "picture": "VA-01", "start": 0, "duration": 3.0, "source": src, "frame": {"zoom": 1.0}, "move": {"zoom": 1.3}},
             {"id": "V2", "picture": "VA-02", "duration": 3.0, "source": src, "frame": {"zoom": 1.0}, "move": {"zoom": 1.3}}]
    voice = [{"id": cid, "audio": f"../../voice/VA-{k}_{cid}.wav", "text": text, "start": start} for k, (cid, text, start, _) in enumerate(LINES, 20)]
    overlay = [{"id": "O1", "start": 3.2, "duration": 2.0, "layer": {"fx": "FX-10", "lines": ["HELLO OBJECT", "Bronze disc and clay vase", "Drawn for the vidkit guide"]}}]
    (folder / "timeline.json").write_text(json.dumps({"schema": "timeline/1", "pictures": {"VA-01": {"file": "../../images/VA-01_disc.png"}, "VA-02": {"file": "../../images/VA-02_vase.png"}},
                                                      "tracks": [{"name": "video", "kind": "video", "clips": clips}, {"name": "titles", "kind": "overlay", "clips": overlay},
                                                                 {"name": "voice", "kind": "voice", "clips": voice}]}), encoding="utf-8")
    return folder


class TestTimelineProject(unittest.TestCase):
    def test_vk167_timeline_project_builds_and_probes(self):
        """VK-167, VK-168: a project with `inputs.timeline` (no script, voice or subtitle file) builds with `video-build`: the video lasts what the timeline says (6 s), the captions are
        written from the text of the lines, the joined voice track is kept when nothing changes, and the loudness is the pack's target."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            folder = make_project(root)
            code, out = run("video-build", str(folder), "--repo", str(root), "--quality", "preview")
            self.assertEqual(code, 0, out)
            build = folder / "build"
            srt = (build / "timeline_subtitles.srt").read_text(encoding="utf-8")
            for _, text, _, _ in LINES:
                self.assertIn(text.split()[0], srt)
            video = next(build.glob("timeline-demo*.mkv"))
            probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout
            self.assertAlmostEqual(float(probe), 6.0, delta=0.2)
            ebur = subprocess.run(["ffmpeg", "-nostats", "-i", str(video), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
            self.assertAlmostEqual(float(re.search(r"I:\s+(-?[\d.]+) LUFS", ebur.split("Summary:")[-1]).group(1)), -14.0, delta=0.5)
            joined = build / "timeline_voice.wav"
            before = joined.stat().st_mtime_ns
            self.assertEqual(run("video-build", str(folder), "--repo", str(root), "--quality", "preview")[0], 0)
            self.assertEqual(joined.stat().st_mtime_ns, before, "the voice track is made again although no line changed")

    def test_vk169_video_timeline_prints_the_table_and_the_broken_rules(self):
        """VK-169: `video-timeline` prints one row per clip with its seconds and exits 0; a gap between two video clips is `TL-02`, exit 1, with a `fix`, and nothing is drawn; `video-check`
        needs no script, voice or subtitle file and passes."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            folder = make_project(root)
            code, out = run("video-timeline", str(folder), "--repo", str(root))
            self.assertEqual(code, 0, out)
            self.assertIn("V2", out)
            self.assertIn("6.000", out)
            as_json = io.StringIO()
            with contextlib.redirect_stdout(as_json), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(["video-timeline", str(folder), "--repo", str(root), "--json"]), 0)
            self.assertEqual(json.loads(as_json.getvalue())["timeline"]["seconds"], 6.0)
            self.assertEqual(run("video-check", str(folder), "--repo", str(root))[0], 0)
            data = json.loads((folder / "timeline.json").read_text(encoding="utf-8"))
            data["tracks"][0]["clips"][1]["start"] = 3.5
            (folder / "timeline.json").write_text(json.dumps(data), encoding="utf-8")
            code, out = run("video-timeline", str(folder), "--repo", str(root))
            self.assertEqual(code, 1, out)
            self.assertIn("TL-02", out)
            self.assertIn("fix:", out)
            code, out = run("video-build", str(folder), "--repo", str(root), "--quality", "preview")
            self.assertEqual(code, 1, out)
            self.assertIn("TL-02", out)

    def test_vk168_timeline_requires_register(self):
        """VK-168: a project that names `inputs.timeline` but no `inputs.register` is refused with a fix; a picture missing from the register is refused by the build."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            folder = make_project(root)
            project = json.loads((folder / "project.json").read_text(encoding="utf-8"))
            register = project["inputs"].pop("register")
            (folder / "project.json").write_text(json.dumps(project), encoding="utf-8")
            code, out = run("video-timeline", str(folder), "--repo", str(root))
            self.assertEqual(code, 1, out)
            self.assertIn("register", out)
            project["inputs"]["register"] = register
            (folder / "project.json").write_text(json.dumps(project), encoding="utf-8")
            script = root / VIDEO / "script.md"
            script.write_text("\n".join(l for l in script.read_text(encoding="utf-8").splitlines() if "VA-02" not in l) + "\n", encoding="utf-8")
            code, out = run("video-timeline", str(folder), "--repo", str(root))
            self.assertEqual(code, 1, out)
            self.assertIn("not in the asset register", out)

    def test_vk168_compose_picks_the_timeline_path(self):
        """VK-168: `compose_video` builds a project that names `inputs.timeline` from the timeline (scenes `SC-V1`, `SC-V2`, the joined voice track as the voice, the captions from the lines),
        and `video-make` then writes the manifest, `video-check` passes and `video-next` asks for the review, with no script, voice or subtitle file."""
        from vidkit.project import JsonNichePackLoader
        from vidkit.project.impl.video_build_cli import compose_video
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            folder = make_project(root)
            project = JsonProjectLoader(root).load(folder)
            built, _, _ = compose_video(project, JsonNichePackLoader(root).load(project.niche), quality="preview", dry=False)
            self.assertEqual(built.scene.scene_names, ("SC-V1", "SC-V2"))
            self.assertEqual(built.voice.name, "timeline_voice.wav")
            self.assertEqual(len(built.cues) >= 1 and built.cues[0].path, built.voice)
            code, out = run("video-make", str(folder), "--repo", str(root), "--no-sheets")
            self.assertEqual(code, 0, out)
            self.assertTrue((folder / "build-manifest.json").is_file())
            self.assertEqual(run("video-check", str(folder), "--repo", str(root))[0], 0)
            self.assertIn("review", run("video-next", str(folder), "--repo", str(root))[1])

    def test_vk167_video_sound_reads_the_scene_file_of_a_timeline_build(self):
        """VK-167, EPIC-041G (2026-12-04): `video-sound` on a timeline project takes the scene file from the build (no `scenes.json` is needed) and measures the voice track."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            folder = make_project(root)
            code, out = run("video-sound", str(folder), "--repo", str(root))
            self.assertEqual(code, 0, out)
            self.assertIn("whole video", out)

    def test_regression_no_caption_removes_the_old_file(self):
        """VK-167, independent review of EPIC-041 B..E (2026-12-04): when no line has a subtitle the build is refused with a fix and the caption file of an earlier build is removed; a timeline with no voice track is refused too."""
        from vidkit.core import VidkitError
        from vidkit.project import JsonNichePackLoader
        from vidkit.project.impl.video_build_cli import compose_video
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            folder = make_project(root)
            data = json.loads((folder / "timeline.json").read_text(encoding="utf-8"))
            voice = next(t for t in data["tracks"] if t["kind"] == "voice")
            for c in voice["clips"]:
                c["subtitle"] = False
            (folder / "timeline.json").write_text(json.dumps(data), encoding="utf-8")
            project = JsonProjectLoader(root).load(folder)
            project.subtitles.parent.mkdir(parents=True, exist_ok=True)
            project.subtitles.write_text("old", encoding="utf-8")
            pack = JsonNichePackLoader(root).load(project.niche)
            with self.assertRaises(VidkitError) as cm:
                compose_video(project, pack, quality="preview", dry=False)
            self.assertTrue(cm.exception.fix)
            self.assertFalse(project.subtitles.exists())
            data["tracks"] = [t for t in data["tracks"] if t["kind"] != "voice"]
            (folder / "timeline.json").write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(VidkitError) as cm:
                compose_video(project, pack, quality="preview", dry=False)
            self.assertIn("voice", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
