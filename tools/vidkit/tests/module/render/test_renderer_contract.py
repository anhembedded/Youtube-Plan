import tempfile
import unittest
from pathlib import Path

from tests.contracts import check_samples
from tests.fakes.doubles import FakeLayer, FakeStopwatch, RecordingEncoder, make_ctx
from vidkit.core import Composition
from tests.fakes.segments import MemorySegmentStore
from vidkit.render import AlphaSceneRenderer, CachedSceneRenderer, FrameSceneRenderer, ParallelSceneRenderer, SceneRenderer
from vidkit.scene import LayeredScene, ReflectiveFingerprinter


def scene():
    return LayeredScene("SC-R", Composition(40, 12, 30, 12 / 30), (FakeLayer((0.0, 2.0)),))


class TestEveryRenderer(unittest.TestCase):
    SAMPLES = {FrameSceneRenderer: lambda: FrameSceneRenderer(FakeStopwatch()), ParallelSceneRenderer: lambda: ParallelSceneRenderer(FakeStopwatch(), 2, 4),
               AlphaSceneRenderer: lambda: AlphaSceneRenderer(FakeStopwatch()),
               CachedSceneRenderer: lambda: CachedSceneRenderer(FakeStopwatch(), FrameSceneRenderer(FakeStopwatch()), MemorySegmentStore(), ReflectiveFingerprinter(), "s", 1 << 30)}

    def test_every_renderer_satisfies_the_contract(self):
        """VK-47, VK-02, VK-01: each renderer gives frame i equal to frame i of its own full render, refuses frames outside the scene, and hands
        the encoder exactly `composition.frames` frames of width x height x 3 bytes."""
        for cls, r in check_samples(self, SceneRenderer, self.SAMPLES):
            with self.subTest(cls.__name__), tempfile.TemporaryDirectory() as tmp:
                enc, sc, ctx = RecordingEncoder(), scene(), make_ctx()
                r.render(sc, ctx, enc, None, Path(tmp) / "o.bin")
                mode, depth = ("RGBA", 4) if cls is AlphaSceneRenderer else ("RGB", 3)       # the alpha renderer keeps the alpha channel (VK-140)
                self.assertEqual((len(enc.frames), len(enc.frames[0])), (12, 40 * 12 * depth))
                self.assertEqual(r.frame(sc, 5, ctx).convert(mode).tobytes(), enc.frames[5])
                with self.assertRaises(ValueError):
                    r.frame(sc, 12, ctx)
