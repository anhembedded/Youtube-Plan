"""EPIC-045C: named easings pickle, fingerprint for the scene cache, and keep their old values (VK-130, VK-145)."""
import math
import pickle
import unittest

from vidkit.core import CubicBezierEasing, StandardEasingResolver
from vidkit.core.impl.named_easings import BackEasing, BounceEasing, ElasticEasing, ExpoEasing, PowerEasing
from vidkit.scene import ReflectiveFingerprinter

R = StandardEasingResolver()
MODES = ("in", "out", "in_out")


def _old_mode(f, mode):
    """The pre-EPIC-045C closure builder, kept here as the reference the new classes must equal."""
    if mode == "in":
        return f
    if mode == "out":
        return lambda u: 1.0 - f(1.0 - u)
    return lambda u: f(2 * u) / 2.0 if u < 0.5 else 1.0 - f(2 * (1.0 - u)) / 2.0


def _bounce_out(u):
    n, d = 7.5625, 2.75
    if u < 1 / d:
        return n * u * u
    if u < 2 / d:
        u -= 1.5 / d
        return n * u * u + 0.75
    if u < 2.5 / d:
        u -= 2.25 / d
        return n * u * u + 0.9375
    u -= 2.625 / d
    return n * u * u + 0.984375


def _references(mode):
    elastic = lambda u: 0.0 if u <= 0.0 else 1.0 if u >= 1.0 else -(2.0 ** (10.0 * u - 10.0)) * math.sin((u * 10.0 - 10.75) * (2.0 * math.pi / 3.0))
    return [
        (PowerEasing(2, mode), _old_mode(lambda u: u ** 2, mode)),
        (PowerEasing(3, mode), _old_mode(lambda u: u ** 3, mode)),
        (PowerEasing(4, mode), _old_mode(lambda u: u ** 4, mode)),
        (PowerEasing(5, mode), _old_mode(lambda u: u ** 5, mode)),
        (ExpoEasing(mode), _old_mode(lambda u: 0.0 if u <= 0.0 else 2.0 ** (10.0 * (u - 1.0)), mode)),
        (BackEasing(mode), _old_mode(lambda u: u * u * ((2.70158) * u - 1.70158), mode)),
        (BackEasing(mode, 2.5), _old_mode(lambda u: u * u * ((3.5) * u - 2.5), mode)),
        (ElasticEasing(mode), _old_mode(elastic, mode)),
        (BounceEasing(mode), _old_mode(lambda u: 1.0 - _bounce_out(1.0 - u), mode)),
    ]


class TestEpic045cEasingPickle(unittest.TestCase):
    def test_vk130_every_catalogue_easing_pickles_and_keeps_its_values(self):
        """VK-130: each catalogue easing survives pickle (worker processes, Windows spawn) with equal values."""
        for name in R.names():
            with self.subTest(name):
                curve = R.resolve(name)
                clone = pickle.loads(pickle.dumps(curve))
                for i in range(101):
                    self.assertEqual(clone.value(i / 100), curve.value(i / 100))

    def test_vk145_every_catalogue_easing_can_be_fingerprinted_and_is_stable(self):
        """VK-145: the scene cache accepts every catalogue easing; the digest is equal for equal curves."""
        for name in R.names():
            with self.subTest(name):
                a = ReflectiveFingerprinter().fingerprint(R.resolve(name))
                b = ReflectiveFingerprinter().fingerprint(R.resolve(name))
                self.assertEqual(a, b)

    def test_vk145_different_curves_have_different_digests(self):
        """VK-145: in_cubic and out_cubic do not share a cache key."""
        fp = ReflectiveFingerprinter()
        self.assertNotEqual(fp.fingerprint(R.resolve("in_cubic")), fp.fingerprint(R.resolve("out_cubic")))
        self.assertNotEqual(fp.fingerprint(PowerEasing(2, "in")), fp.fingerprint(PowerEasing(3, "in")))
        self.assertNotEqual(fp.fingerprint(BackEasing("out", 1.7)), fp.fingerprint(BackEasing("out", 2.5)))

    def test_vk145_parameterised_easings_outside_the_catalogue_pickle_and_fingerprint(self):
        """VK-145: a custom Back overshoot and a cubic Bezier survive pickle and fingerprinting."""
        for curve in (BackEasing("in_out", 2.5), PowerEasing(5, "out"), CubicBezierEasing(0.25, 0.1, 0.25, 1.0)):
            with self.subTest(type(curve).__name__):
                clone = pickle.loads(pickle.dumps(curve))
                self.assertEqual(clone.value(0.37), curve.value(0.37))
                self.assertEqual(ReflectiveFingerprinter().fingerprint(clone), ReflectiveFingerprinter().fingerprint(curve))

    def test_vk130_values_equal_the_old_closure_versions(self):
        """VK-130: in, out and in_out of every family equal the pre-change formulas to 1e-12."""
        for mode in MODES:
            for new, old in _references(mode):
                for i in range(1001):
                    u = i / 1000
                    with self.subTest(type(new).__name__, mode=mode, u=u):
                        self.assertLess(abs(new.value(u) - old(u)), 1e-12)

    def test_vk130_easings_hold_no_function(self):
        """VK-130: no easing instance stores a function, lambda or closure."""
        for name in R.names():
            curve = R.resolve(name)
            for key, val in vars(curve).items():
                with self.subTest(name, attr=key):
                    self.assertFalse(callable(val), f"{name}.{key} is callable")


if __name__ == "__main__":
    unittest.main()
