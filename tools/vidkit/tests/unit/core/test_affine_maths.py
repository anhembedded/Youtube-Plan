import math
import unittest

from vidkit.core import Affine, Rect


class TestAffineMaths(unittest.TestCase):
    def test_affine_apply_point_then_and_inverse(self):
        a = Affine.scale(2, cx=1, cy=1).then(Affine.translate(5, -1))
        self.assertEqual(a.apply_point(2, 1), (8.0, 0.0))
        x, y = a.inverse().apply_point(*a.apply_point(3.5, -2.25))
        self.assertAlmostEqual(x, 3.5)
        self.assertAlmostEqual(y, -2.25)

    def test_affine_rotate_about_a_point(self):
        """VK-04: a quarter turn about (10, 10) moves (11, 10) to (10, 9) (counter-clockwise, y down) and keeps the centre."""
        r = Affine.rotate(90, 10, 10)
        self.assertEqual(tuple(round(v, 9) for v in r.apply_point(11, 10)), (10.0, 9.0))
        self.assertEqual(tuple(round(v, 9) for v in r.apply_point(10, 10)), (10.0, 10.0))
        x, y = r.apply_point(7, 3)                                   # a turn keeps the distance to the centre
        self.assertAlmostEqual((x - 10) ** 2 + (y - 10) ** 2, 3 ** 2 + 7 ** 2)
        x, y = Affine.rotate(30, 4, 5).then(Affine.rotate(-30, 4, 5)).apply_point(8, 1)
        self.assertAlmostEqual(x, 8)
        self.assertAlmostEqual(y, 1)

    def test_transform_map_rect(self):
        self.assertEqual(Affine.scale(2).map_rect(Rect(1, 1, 2, 3)), Rect(2, 2, 4, 6))
        box = Affine.rotate(45, 0, 0).map_rect(Rect(0, 0, 1, 1))
        self.assertAlmostEqual(box.width, math.sqrt(2))
