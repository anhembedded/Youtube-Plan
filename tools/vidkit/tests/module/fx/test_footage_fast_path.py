"""VK-97: the full-frame shortcut of FX-17 gives the same bytes as sampling, with either sampler."""
import unittest

from PIL import Image

from vidkit.core import Composition, Crop, CvCubicSampler, Ctx, PaddedLanczosSampler, Picture, PillowCanvasFactory, Theme
from vidkit.fx import FootageLayer
from vidkit.scene import LayeredScene


class _Clip:
    fps, frames = 10.0, 20

    def __init__(self, picture):
        self._picture, self.size = picture, picture.size

    def frame(self, index):
        return self._picture

    def layout_boxes(self):
        return ()


class _Counting(PaddedLanczosSampler):
    calls = 0

    def sample_uncached(self, picture, crop, frame_size):
        self.calls += 1
        return super().sample_uncached(picture, crop, frame_size)


class TestFootageFastPath(unittest.TestCase):
    def setUp(self):
        self.picture = Image.merge("RGB", [Image.effect_noise((64, 36), 70) for _ in range(3)])

    def frame(self, sampler, t=0.5, **extra):
        layer = FootageLayer(_Clip(self.picture), sampler, "NARA", (0.0, 2.0), **extra)
        scene = LayeredScene("S", Composition(64, 36, 10, 2.0), (layer,))
        return scene.frame(t, Ctx(Theme(), None, None, None, PillowCanvasFactory()))

    def test_identity_view_skips_sampling_and_matches_both_samplers_byte_for_byte(self):
        """VK-97, D-146: the pixels the shortcut writes are the pixels each sampler would have produced."""
        for sampler in (PaddedLanczosSampler(), CvCubicSampler()):
            sampled = sampler.sample_uncached(Picture(self.picture, (0, 0, 0)), Crop(0, 0, 64), (64, 36)).convert("RGB")
            self.assertEqual(sampled.tobytes(), self.picture.tobytes(), type(sampler).__name__)
        counting = _Counting()
        self.assertEqual(self.frame(counting).convert("RGB").tobytes(), self.picture.tobytes())
        self.assertEqual(counting.calls, 0)

    def test_fade_grain_push_and_a_rect_keep_their_behaviour(self):
        """VK-97: a push or a rect still samples; a fade of an identity view composites as before."""
        for extra in ({"push": 0.1}, {"rect": (0.0, 0.0, 0.5, 0.5)}):
            counting = _Counting()
            self.frame(counting, **extra)
            self.assertEqual(counting.calls, 1, extra)
        faded = self.frame(_Counting(), t=0.25, fade=(0.5, 0.0))
        back = Image.new("RGBA", (64, 36), Theme().background + (255,))
        over = self.picture.convert("RGBA")
        over.putalpha(128)
        back.alpha_composite(over)
        self.assertEqual(faded.tobytes(), back.tobytes())


if __name__ == "__main__":
    unittest.main()
