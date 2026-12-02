"""Unit tests for the named light and texture effects (VK-132, D-199 section 3.5)."""
import unittest

from PIL import Image, ImageChops

from vidkit.core import VidkitError
from vidkit.fx import ChromaticOffset, EffectSpec, FilmGrain, Glow, LightSweep, StandardLightEffects, Vignette
from vidkit.fx.impl.surface_texture import grain_tile

FLAT = Image.new("RGB", (64, 48), (100, 100, 100))
HALF = Image.new("RGB", (64, 48), (0, 0, 0))
HALF.paste((255, 255, 255), (0, 0, 32, 48))
C = StandardLightEffects()


def _same(a, b) -> bool:
    return ImageChops.difference(a, b).getbbox() is None


class TestVk132LightEffects(unittest.TestCase):
    def test_vk132_every_effect_keeps_the_size_and_is_deterministic(self):
        """VK-132: each effect returns a picture of the same size, and the same input gives the same output."""
        for name in C.names():
            with self.subTest(name):
                e = C.make(EffectSpec(name))
                a, b = e.apply(HALF, 0.4, 0.5), C.make(EffectSpec(name)).apply(HALF, 0.4, 0.5)
                self.assertEqual(a.size, HALF.size)
                self.assertTrue(_same(a, b))

    def test_vk132_glow_only_adds_light_next_to_bright_parts(self):
        """VK-132: glow brightens the dark side next to a bright area and never darkens."""
        out = Glow(8.0, 0.8, 128).apply(HALF, 0.0, 0.0)
        self.assertGreater(out.getpixel((36, 24))[0], 0)
        self.assertGreaterEqual(min(o - h for o, h in zip(out.getpixel((10, 10)), HALF.getpixel((10, 10)))), 0)

    def test_vk132_grain_is_seeded_and_moves_between_frames(self):
        """VK-132: the same seed gives the same grain; another seed and another frame differ."""
        a = FilmGrain(0.2, 1).apply(FLAT, 0.0, 0.0)
        self.assertTrue(_same(a, FilmGrain(0.2, 1).apply(FLAT, 0.0, 0.0)))
        self.assertFalse(_same(a, FilmGrain(0.2, 2).apply(FLAT, 0.0, 0.0)))
        self.assertFalse(_same(a, FilmGrain(0.2, 1).apply(FLAT, 0.5, 0.0)))
        self.assertTrue(_same(grain_tile(0.1, 5), grain_tile(0.1, 5)))

    def test_vk132_vignette_darkens_corners_not_centre(self):
        """VK-132: the corner gets darker, the centre stays."""
        out = Vignette(0.8).apply(FLAT, 0.0, 0.0)
        self.assertLess(out.getpixel((0, 0))[0], 100)
        self.assertEqual(out.getpixel((32, 24)), (100, 100, 100))

    def test_vk132_sweep_moves_across_the_span_and_chromatic_splits_channels(self):
        """VK-132: the light band is at a different place at the start and the end; chromatic offset moves red and blue apart."""
        s = LightSweep(0.3, 1.0)
        self.assertFalse(_same(s.apply(FLAT, 0.0, 0.2), s.apply(FLAT, 0.0, 0.8)))
        out = ChromaticOffset(3.0).apply(HALF, 0.0, 0.0)
        self.assertNotEqual(out.getpixel((31, 10))[0], out.getpixel((31, 10))[2])

    def test_vk132_unknown_name_and_bad_number_name_the_fix(self):
        """VK-132: a typo gets a hint; a number out of range names the range."""
        with self.assertRaises(VidkitError) as cm:
            C.make(EffectSpec("glo"), "SC-1/effects/0")
        self.assertIn("glow", cm.exception.fix)
        with self.assertRaises(VidkitError) as cm2:
            C.make(EffectSpec("vignette", (("amount", 2.0),)), "SC-1/effects/0")
        self.assertIn("between 0 and 1", cm2.exception.fix)
        with self.assertRaises(VidkitError):
            C.make(EffectSpec("vignette", (("size", 1.0),)))


if __name__ == "__main__":
    unittest.main()
