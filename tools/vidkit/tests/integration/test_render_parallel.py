import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeStopwatch, make_ctx, make_picture
from vidkit.core import Composition
from vidkit.media import FallbackProbe, FfmpegEncoder, FfmpegInfoProbe, FfprobeProbe
from vidkit.niche import SingleObjectRequest, SingleObjectUseCase
from vidkit.render import FrameSceneRenderer, ParallelSceneRenderer


class TestParallelThroughFfmpeg(unittest.TestCase):
    def test_parallel_and_sequential_renders_give_clips_of_the_same_size_and_length(self):
        """VK-32, VK-03: a 1 s clip rendered on two worker processes through the real encoder has the composition's size, fps and length, and the
        same decoded content as the sequential render (same bytes in, same file out)."""
        comp = Composition(270, 480, 30, 1.0)
        scene = SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "Short sword", "The Met", comp))
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        with tempfile.TemporaryDirectory() as tmp:
            outs = {}
            for name, renderer in (("seq", FrameSceneRenderer(FakeStopwatch())), ("par", ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=5))):
                outs[name] = Path(tmp) / f"{name}.mp4"
                renderer.render(scene, make_ctx(), FfmpegEncoder(), None, outs[name])
                facts = probe.facts(outs[name])
                self.assertEqual((facts.width, facts.height, facts.video_streams), (270, 480, 1), name)
                self.assertAlmostEqual(facts.duration, 1.0, delta=1 / 30)
            self.assertEqual(outs["seq"].read_bytes(), outs["par"].read_bytes())
