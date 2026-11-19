import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeImageSource, FakeStopwatch, RecordingEncoder, make_ctx, make_picture
from vidkit.assets import AssetError
from vidkit.core import FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, SoundMixer
from vidkit.project import AmnFxDemoSpecs, StandardFxDemoSuite
from vidkit.render import FrameSceneRenderer

SIZE = (36, 64)


def specs():
    return AmnFxDemoSpecs(FakeImageSource(make_picture(400, 300)), PaddedLanczosSampler(), PillowFrameBlender(),
                          PlannedCameraFactory(FocusCropPlanner(0.5, SIZE[1]), SmoothStep()), SIZE, fps=4)


def sounds(folder: Path) -> Path:
    for n in range(1, 9):
        (folder / f"SFX-0{n}_x.mp3").write_bytes(b"x")
    return folder


class RecordingMixer(SoundMixer):
    def __init__(self):
        self.calls = []

    def mix(self, cues, seconds, out, loudness=None):
        self.calls.append((list(cues), seconds))
        Path(out).write_bytes(b"wav")
        return Path(out)


class TestFxDemos(unittest.TestCase):
    def test_there_is_one_demo_per_installed_effect_in_catalogue_order(self):
        """D-078: the demo set has exactly the effects of the index (FX-01 to FX-13), once each and in order, each with a scene and sounds."""
        with tempfile.TemporaryDirectory() as tmp:
            demos = specs().demos(Path(tmp), sounds(Path(tmp)))
        self.assertEqual([d.fx_id for d in demos], [f"FX-{n:02d}" for n in range(1, 14)] + ["FX-24", "FX-25"])
        self.assertTrue(all(d.cues and d.scene.composition.size == SIZE for d in demos))

    def test_sound_gains_follow_the_channel_levels(self):
        """The gain of a sound is (voice level + its level against the voice + demo boost - the file's own mean): chime (-20 dB against the voice,
        file mean -24.6 dB) gets -22 - 20 + 10 + 24.6 = -7.4 dB."""
        with tempfile.TemporaryDirectory() as tmp:
            demos = specs().demos(Path(tmp), sounds(Path(tmp)))
        chime = next(c for c in demos[2].cues if c.path.name.startswith("SFX-02"))
        self.assertAlmostEqual(chime.gain_db, -7.4, places=6)

    def test_a_missing_sound_file_is_an_asset_error_with_a_fix(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(AssetError) as cm:
            specs().demos(Path(tmp), Path(tmp))
        self.assertIn("fix:", str(cm.exception))

    def test_suite_mixes_to_the_scene_length_and_renders_every_demo(self):
        """Each demo is mixed to its scene's length, rendered and encoded with that mix into `<FX-nn>_<slug>.mp4`; the temporary mix is removed."""
        mixer, encoder = RecordingMixer(), RecordingEncoder()
        suite = StandardFxDemoSuite(specs(), make_ctx(), FrameSceneRenderer(FakeStopwatch()), encoder, mixer)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            clips = suite.build(Path(tmp), sounds(Path(tmp)), out)
            self.assertEqual([c.name for c in clips][:3], ["FX-01_micro-push.mp4", "FX-02_pan-and-tilt-reveal.mp4", "FX-03_spotlight.mp4"])
            self.assertEqual(len(clips), 15)
            self.assertEqual(sorted(p.suffix for p in out.iterdir()), [".mp4"] * 15)
        self.assertEqual([s for _, s in mixer.calls][:2], [5.0, 5.0])
        self.assertEqual(mixer.calls[9][1], 6.0)


class FailingRenderer(FrameSceneRenderer):
    def render(self, scene, ctx, encoder, audio, out):
        raise RuntimeError("render failed")


class TestSuiteFailure(unittest.TestCase):
    def test_a_failed_render_leaves_no_sound_file_in_the_output_folder(self):
        """Review of EPIC-009P: the mixed sound is kept in a scratch folder, so when a render fails nothing but the clips already finished stays in `out`."""
        suite = StandardFxDemoSuite(specs(), make_ctx(), FailingRenderer(FakeStopwatch()), RecordingEncoder(), RecordingMixer())
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            with self.assertRaises(RuntimeError):
                suite.build(Path(tmp), sounds(Path(tmp)), out)
            self.assertEqual(list(out.glob("*.wav")), [])
