"""Unit tests for the seeded particle field (VK-133, D-199 section 3.6)."""
import unittest

from vidkit.core import Span, VidkitError
from vidkit.fx import ParticleField, ParticlePreset, StandardParticlePresets, preset_from
from vidkit.fx.impl.particle_field import MAX_PARTICLES, PREVIEW_PARTICLES

P = StandardParticlePresets()


def _field(seed=1, count=50, region=(0.0, 0.0, 1.0, 1.0), preset="snow"):
    return ParticleField(Span(0.0, 4.0), P.get(preset), count, seed, region)


class TestVk133Particles(unittest.TestCase):
    def test_vk133_same_seed_same_positions_other_seed_differs(self):
        """VK-133: positions depend only on the seed, the index and t."""
        self.assertEqual(_field(3).positions(1.5, 50), _field(3).positions(1.5, 50))
        self.assertNotEqual(_field(3).positions(1.5, 50), _field(4).positions(1.5, 50))

    def test_vk133_particles_never_leave_the_region(self):
        """VK-133: every particle stays inside the region at every time."""
        region = (0.2, 0.3, 0.6, 0.9)
        f = _field(region=region)
        for t in (0.0, 1.3, 7.7, 40.0):
            for x, y, _ in f.positions(t, 50):
                self.assertTrue(region[0] <= x <= region[2] and region[1] <= y <= region[3], (t, x, y))

    def test_vk133_snow_falls_and_embers_rise(self):
        """VK-133: after a small step snow moves down (y grows) and embers move up on average."""
        for name, sign in (("snow", 1), ("embers", -1)):
            f = _field(preset=name, count=60)
            a, b = f.positions(0.0, 60), f.positions(0.1, 60)
            moved = sum(((y2 - y1 + 0.5) % 1.0 - 0.5) for (_, y1, _), (_, y2, _) in zip(a, b))
            self.assertGreater(moved * sign, 0, name)

    def test_vk133_count_above_the_ceiling_and_bad_region_name_the_fix(self):
        """VK-133: more than 500 particles or a region outside the frame is refused with a fix."""
        with self.assertRaises(VidkitError) as cm:
            _field(count=MAX_PARTICLES + 1)
        self.assertIn(str(MAX_PARTICLES), cm.exception.fix)
        with self.assertRaises(VidkitError) as cm2:
            _field(region=(0.5, 0.0, 0.2, 1.0))
        self.assertIn("region", cm2.exception.fix)

    def test_vk133_preview_frames_cap_the_count(self):
        """VK-133: a 480 px wide preview draws at most 100 particles; a 1080 px frame draws them all."""
        f = _field(count=300)
        self.assertEqual((f.shown(480), f.shown(1080)), (PREVIEW_PARTICLES, 300))

    def test_vk133_unknown_preset_hints_and_pack_presets_extend_the_table(self):
        """VK-133: a typo names the nearest preset; a pack preset joins the table and can replace a built-in."""
        with self.assertRaises(VidkitError) as cm:
            P.get("snw", "SC-1")
        self.assertIn("snow", cm.exception.fix)
        mine = preset_from("fog", {"size": 20, "alpha": 0.2, "vy": 0.01, "count": 30})
        self.assertEqual(StandardParticlePresets({"fog": mine}).get("fog").count, 30)
        self.assertEqual(StandardParticlePresets({"snow": mine}).get("snow").size, 20.0)
        with self.assertRaises(VidkitError):
            ParticlePreset("bad", 0.0, 0, 0, 0, (1, 1, 1), 0.5, "dot", 0.0, 1)


if __name__ == "__main__":
    unittest.main()
