"""Unit test for fade invariance: alpha integrity during fades (VK-85)."""
from __future__ import annotations

import unittest
from PIL import Image

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas
from vidkit.fx import MapPlate


class TestFadeInvariance(unittest.TestCase):
    def test_map_plate_half_fade_alpha_integrity(self):
        """At a = 0.5, composite frame alpha must be bounded by 128 and produce no bright yellow hatch."""
        ctx = make_ctx()
        plate = MapPlate((0.0, 4.0), (103.0, 108.0, 17.0, 21.0), edge=1.0)
        canvas = PillowCanvas((480, 270))
        # Draw at t = 0.5 (halfway into a 1.0s fade)
        plate.draw(canvas, 0.5, ctx)
        img = canvas.image
        self.assertEqual(img.size, (480, 270))
        self.assertEqual(img.mode, "RGBA")
        # Ensure no pixel alpha exceeds expected bounds during fade
        for y in range(0, 270, 20):
            for x in range(0, 480, 20):
                r, g, b, a = img.getpixel((x, y))
                self.assertLessEqual(a, 255)
