import unittest

from vidkit.core import CameraBox, Crop, Rect, Span, TextShadow, TextStyle, VidkitError


class TestSpan(unittest.TestCase):
    def test_span_rejects_empty_with_a_fix(self):
        """VK-42: an empty span (maybe from subtitle marks) is a VidkitError with a fix."""
        for a, b in ((1.0, 1.0), (2.0, 1.0)):
            with self.assertRaises(VidkitError) as cm:
                Span(a, b)
            self.assertIn("fix:", str(cm.exception))

    def test_span_contains_is_half_open(self):
        """VK-01: start is inside, end is outside."""
        s = Span(0.5, 2.0)
        self.assertEqual((s.contains(0.4999), s.contains(0.5), s.contains(1.9999), s.contains(2.0)), (False, True, True, False))
        self.assertEqual(s.duration, 1.5)


class TestRect(unittest.TestCase):
    def test_rect_rejects_inverted_bounds(self):
        with self.assertRaises(ValueError):
            Rect(5, 0, 4, 1)
        with self.assertRaises(ValueError):
            Rect(0, 5, 1, 4)

    def test_rect_intersects_is_strict_on_touching(self):
        """VK-08: two rectangles that only share an edge do not intersect (the old protected-region check)."""
        a = Rect(0, 0, 10, 10)
        self.assertFalse(a.intersects(Rect(10, 0, 20, 10)))
        self.assertFalse(a.intersects(Rect(0, 10, 10, 20)))
        self.assertTrue(a.intersects(Rect(9.99, 9.99, 20, 20)))

    def test_rect_intersection_and_clip(self):
        a = Rect(0, 0, 10, 10)
        self.assertEqual(a.intersection(Rect(5, 5, 20, 20)), Rect(5, 5, 10, 10))
        self.assertIsNone(a.intersection(Rect(10, 10, 20, 20)))
        self.assertEqual(Rect(-5, -5, 5, 5).clip(Rect(0, 0, 100, 100)), Rect(0, 0, 5, 5))
        self.assertIsNone(Rect(200, 200, 300, 300).clip(Rect(0, 0, 100, 100)))


class TestCameraAndTextValues(unittest.TestCase):
    def test_camera_values_reject_non_positive_sizes(self):
        with self.assertRaises(ValueError):
            CameraBox(0, 0, 0)
        with self.assertRaises(ValueError):
            Crop(0, 0, -1)

    def test_text_values_reject_out_of_range(self):
        with self.assertRaises(ValueError):
            TextStyle((0, 0, 0), alpha=300)
        with self.assertRaises(ValueError):
            TextStyle((0, 0, 0), stroke_width=-1)
        with self.assertRaises(ValueError):
            TextShadow((0, 0, 0), blur=-1)
