import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeLayer, RecordingEncoder, make_ctx
from vidkit.core import Composition
from vidkit.render import FrameSceneRenderer
from vidkit.scene import LayeredScene


class TestRender(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "fake.bin"

    def _scene(self):
        return LayeredScene("SC-1", Composition(40, 12, 30, 1.0), (FakeLayer((0.0, 1.0)),))

    def test_two_renders_give_identical_frames(self):
        """VK-12 (part, same machine only): rendering twice yields the same bytes for every frame."""
        runs = []
        for _ in range(2):
            enc = RecordingEncoder()
            FrameSceneRenderer().render(self._scene(), make_ctx(), enc, None, self.out)
            runs.append(enc.frames)
        self.assertEqual(len(runs[0]), 30)
        self.assertEqual(runs[0], runs[1])

    def test_frame_alone_equals_frame_in_the_sequence(self):
        enc = RecordingEncoder()
        r = FrameSceneRenderer()
        r.render(self._scene(), make_ctx(), enc, None, self.out)
        self.assertEqual(r.frame(self._scene(), 17, make_ctx()).convert("RGB").tobytes(), enc.frames[17])
