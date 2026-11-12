import unittest

from tests.contracts import check_samples, concrete_subclasses
from vidkit.core import (Easing, FrameBlender, Interpolator, LinearEasing, LinearInterpolator, PillowFrameBlender, SmoothStep, SpringEasing)


class TestEveryEasing(unittest.TestCase):
    SAMPLES = {SmoothStep: SmoothStep, LinearEasing: LinearEasing, SpringEasing: lambda: SpringEasing(0.6)}

    def test_every_easing_satisfies_the_contract(self):
        """VK-47, VK-09: each registered easing starts at 0, ends at exactly 1, clamps its input and has no jump."""
        for cls, e in check_samples(self, Easing, self.SAMPLES):
            with self.subTest(cls.__name__):
                self.assertEqual((e.value(0.0), e.value(1.0)), (0.0, 1.0))
                self.assertEqual((e.value(-3.0), e.value(7.0)), (0.0, 1.0))
                vals = [e.value(i / 1000) for i in range(1001)]
                self.assertLess(max(abs(b - a) for a, b in zip(vals, vals[1:])), 0.05)


class TestEveryInterpolator(unittest.TestCase):
    SAMPLES = {LinearInterpolator: LinearInterpolator}

    def test_every_interpolator_hits_both_ends(self):
        """VK-47, VK-09: blend(a, b, 0) is a and blend(a, b, 1) is b, for numbers and for tuples."""
        for cls, i in check_samples(self, Interpolator, self.SAMPLES):
            with self.subTest(cls.__name__):
                self.assertEqual((i.blend(2.0, 6.0, 0), i.blend(2.0, 6.0, 1)), (2.0, 6.0))
                self.assertEqual((i.blend((1, 2), (5, 10), 0), i.blend((1, 2), (5, 10), 1)), ((1, 2), (5, 10)))


class TestContractMechanism(unittest.TestCase):
    def test_an_implementation_without_a_sample_fails(self):
        """VK-47: a new easing that is not in SAMPLES is caught (the mechanism, shown on a throw-away class)."""
        class Ghost(Easing):
            def _shape(self, u):
                return u
        try:
            with self.assertRaises(AssertionError):
                check_samples(self, Easing, TestEveryEasing.SAMPLES, include_tests=True)
            self.assertIn(Ghost, concrete_subclasses(Easing))
        finally:
            del Ghost
            import gc
            gc.collect()

    def test_blender_has_one_implementation_with_a_sample(self):
        self.assertEqual(check_samples(self, FrameBlender, {PillowFrameBlender: PillowFrameBlender})[0][0], PillowFrameBlender)
