import unittest
from PIL import Image, ImageChops, ImageDraw
from vidkit.fx.impl.cinematic_particles import particle_tile, particle_frame, practical_light


class TestCinematicParticles(unittest.TestCase):
    def test_periodic_subpixel_and_exclusion(self):
        tile = particle_tile("warm-bokeh", (160, 90), 18, 11, (3, 8), 2)
        first = particle_frame(tile, 0, (5, 0), 0.8, ((0, 0, 0.2, 0.2),))
        wrapped = particle_frame(tile, 32, (5, 0), 0.8, ((0, 0, 0.2, 0.2),))
        self.assertIsNone(ImageChops.difference(first, wrapped).getbbox())
        self.assertEqual(first.getpixel((5, 5)), (0, 0, 0))
        fractional = particle_frame(tile, 0.05, (5, 0), 0.8, ())
        zero = particle_frame(tile, 0, (5, 0), 0.8, ())
        self.assertIsNotNone(ImageChops.difference(fractional, zero).getbbox())
        self.assertGreater(max(zero.getchannel("R").getextrema()), 0)

    def test_seed_is_deterministic(self):
        args = ("rain", (160, 90), 40, 7, (1, 5), 1)
        self.assertEqual(particle_tile(*args).tobytes(), particle_tile(*args).tobytes())

    def test_practical_light_spreads_highlights(self):
        frame = Image.new("RGB", (64, 64), (10, 10, 10))
        ImageDraw.Draw(frame).rectangle((30, 30, 34, 34), fill=(255, 220, 180))
        result = practical_light(frame, 180, 3, 0.4)
        self.assertGreater(result.getpixel((28, 32))[0], 10)
        self.assertEqual(result.getpixel((0, 0)), (10, 10, 10))

    def test_preset_colours_differ_between_warm_and_rain(self):
        warm = particle_tile("warm-bokeh", (64, 64), 12, 3, (4, 6), 0)
        rain = particle_tile("rain", (64, 64), 12, 3, (4, 6), 0)
        warm_px = next(p for p in warm.getdata() if p[3] > 0)
        rain_px = next(p for p in rain.getdata() if p[3] > 0)
        self.assertGreater(warm_px[0], warm_px[2])
        self.assertGreater(rain_px[2], rain_px[0])

    def test_default_presets_cover_mist_and_red_glow(self):
        from vidkit.fx.impl.cinematic_particles import default_particle_options
        for kind in ("warm-bokeh", "candle-bokeh", "dust", "sun-dust", "rain", "mist", "red-glow"):
            opts = default_particle_options(kind)
            self.assertGreater(opts["count"], 0)
            self.assertGreater(opts["strength"], 0)
