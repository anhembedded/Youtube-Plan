import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import make_ctx
from tests.module.niche.test_situations import cases
from vidkit.audio import WaveTrackWriter
from vidkit.media import FallbackProbe, FfmpegEncoder, FfmpegInfoProbe, FfprobeProbe
from vidkit.qa import ProbeFactsChecker
from vidkit.render import FrameSceneRenderer, MonotonicStopwatch


class TestSituationsToVideo(unittest.TestCase):
    def test_each_situation_renders_to_a_short_video_that_matches_its_composition(self):
        """VK-37: the five situations (single object, comparison, map journey, archive photo, timeline) each encode to an mp4 of 3 s whose size, frame rate, length and
        streams (picture and a silent track) match their composition."""
        ctx = make_ctx()
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        with tempfile.TemporaryDirectory() as tmp:
            for name, scene in cases().items():
                with self.subTest(name):
                    out = Path(tmp) / (name.replace(" ", "_") + ".mp4")
                    track = WaveTrackWriter().silence(Path(tmp) / "silence.wav", scene.composition.seconds)
                    FrameSceneRenderer(MonotonicStopwatch()).render(scene, ctx, FfmpegEncoder(), track, out)
                    self.assertEqual([p.message for p in ProbeFactsChecker(probe).check(out, scene.composition) if p.severity == "error"], [])
