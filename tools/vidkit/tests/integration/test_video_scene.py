import tempfile
import unittest
from pathlib import Path

from vidkit.media import FallbackProbe, FfmpegInfoProbe, FfprobeProbe
from vidkit.project import JsonProjectLoader, main
from vidkit.project.impl.video_build_cli import compose_video, load_pack

ROOT = Path(__file__).resolve().parents[4]
VIDEO = ROOT / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "dong-son-short-sword-2026" / "produce" / "VP-001_en"


class TestVideoSceneCommand(unittest.TestCase):
    def test_one_scene_of_a_real_project_is_rendered_alone_with_its_own_sound(self):
        """VK-59: `video-scene VP-001 SC-3` writes one clip of the video's size and rate, as long as the scene's slot, with a sound track, and leaves the whole video and its
        manifest alone; a scene the video does not have exits 1 and writes nothing."""
        project = JsonProjectLoader(ROOT).load(VIDEO)
        built, _, _ = compose_video(project, load_pack(project, ROOT))
        slot = built.scene.slots[built.scene.scene_names.index("SC-3")]
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        manifest = VIDEO / "build-manifest.json"
        before = manifest.read_bytes() if manifest.exists() else None
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["video-scene", str(VIDEO), "SC-3", "--out", tmp, "--repo", str(ROOT)]), 0)
            clip = Path(tmp) / f"{project.name}_SC-3.mkv"
            facts = probe.facts(clip)
            self.assertEqual((facts.width, facts.height, facts.video_streams), (1080, 1920, 1))
            self.assertAlmostEqual(facts.duration, slot.frames / project.fps, delta=0.1)
            self.assertEqual(facts.audio_streams, 1)
            from tests.fakes.voices import rms
            fps = project.fps
            whole, part = Path(tmp) / f"{project.name}_mix.wav", clip.with_suffix(".wav")
            window = rms(whole, slot.start / fps, slot.start / fps + 3.0)          # the part of the mix that plays at the start of this scene
            self.assertAlmostEqual(rms(part, 0.0, 3.0) / max(window, 1), 1.0, delta=0.05)
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["video-scene", str(VIDEO), "SC-99", "--out", tmp, "--repo", str(ROOT)]), 1)
            self.assertEqual(list(Path(tmp).glob("*.mkv")), [])
        self.assertEqual(manifest.read_bytes() if manifest.exists() else None, before)


if __name__ == "__main__":
    unittest.main()
