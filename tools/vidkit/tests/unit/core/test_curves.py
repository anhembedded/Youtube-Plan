import unittest

from vidkit.core import LinearEasing, LinearInterpolator, SmoothStep, SpringEasing


def old_ease(t):                       # the ease() of the old render_lib.py
    t = max(0., min(1., t))
    return t * t * (3 - 2 * t)


class EasingContract:
    """VK-09 / VK-47: every easing starts at 0, ends at exactly 1, is continuous and clamps its input."""

    def make(self):
        raise NotImplementedError

    def test_easing_contract_ends_and_continuity(self):
        e = self.make()
        self.assertEqual((e.value(0.0), e.value(1.0)), (0.0, 1.0))
        self.assertEqual((e.value(-3.0), e.value(7.0)), (0.0, 1.0))
        vals = [e.value(i / 1000) for i in range(1001)]
        self.assertLess(max(abs(b - a) for a, b in zip(vals, vals[1:])), 0.05)


class TestSmoothStep(EasingContract, unittest.TestCase):
    make = lambda self: SmoothStep()

    def test_smoothstep_matches_the_old_ease_at_sample_points(self):
        for u in (-1, 0, 0.1, 0.25, 0.5, 0.9, 1, 2):
            self.assertEqual(SmoothStep().value(u), old_ease(u))


class TestLinear(EasingContract, unittest.TestCase):
    make = lambda self: LinearEasing()


class TestSpring(EasingContract, unittest.TestCase):
    make = lambda self: SpringEasing(0.6)

    def test_spring_settles_and_overshoots_within_the_bound(self):
        """VK-09: the spring ends at exactly 1 and overshoots by e.g. at most 10 percent."""
        vals = [SpringEasing(0.6).value(i / 1000) for i in range(1001)]
        self.assertEqual(vals[-1], 1.0)
        self.assertGreater(max(vals), 1.0)
        self.assertLess(max(vals), 1.10)

    def test_spring_rejects_bad_damping(self):
        for z in (0, 1, -0.1, 2):
            with self.assertRaises(ValueError):
                SpringEasing(z)


class TestInterpolator(unittest.TestCase):
    def test_interpolator_contract_ends(self):
        i = LinearInterpolator()
        for a, b in ((0.0, 10.0), ((0, 0, 0), (255, 128, 64))):
            self.assertEqual(i.blend(a, b, 0.0), a if isinstance(a, float) else tuple(float(x) for x in a))
            self.assertEqual(i.blend(a, b, 1.0), b if isinstance(b, float) else tuple(float(x) for x in b))

    def test_blend_does_not_clamp(self):
        self.assertEqual(LinearInterpolator().blend(0.0, 10.0, 1.5), 15.0)

    def test_blend_rejects_mixed_kinds(self):
        for a, b in ((1.0, (1.0, 2.0)), ((1.0,), (1.0, 2.0))):
            with self.assertRaises(ValueError):
                LinearInterpolator().blend(a, b, 0.5)

    def test_interpolate_through_easing_holds_the_ends_outside_the_range(self):
        """VK-09: a clamped interpolation is blend(a, b, easing.value(progress))."""
        e, i = SmoothStep(), LinearInterpolator()
        t0, t1 = 1.0, 3.0
        at = lambda t: i.blend(10.0, 20.0, e.value((t - t0) / (t1 - t0)))
        self.assertEqual((at(0.0), at(1.0), at(3.0), at(9.0)), (10.0, 10.0, 20.0, 20.0))
