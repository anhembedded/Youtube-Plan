"""Unit tests for the FX-08 map additions: filled and descending windows, perspective tilt, tracks, zones, glass style, chart tone (VK-72, EPIC-018H)."""
from __future__ import annotations

import math
import unittest

from PIL import Image

from vidkit.core import Picture, Theme, VidkitError
from vidkit.fx import ChartTone, GlassMapStyle, MapStyle
from vidkit.fx.impl.map_tracks import norm_tracks, norm_zones
from vidkit.fx.impl.map_view import descend_window, fill_window, perspective_coeffs


class TestMapView(unittest.TestCase):
    def test_vk_72_fill_window_matches_frame_aspect(self):
        """VK-72: a filled window is widened until a degree-true map has the frame's shape, around the same centre."""
        lon0, lon1, lat0, lat1 = fill_window((105.0, 110.0, 15.0, 20.0), (1920, 1080))
        self.assertAlmostEqual((lon0 + lon1) / 2, 107.5)
        self.assertAlmostEqual((lat0 + lat1) / 2, 17.5)
        ratio = (lon1 - lon0) * math.cos(math.radians(17.5)) / (lat1 - lat0)
        self.assertAlmostEqual(ratio, 1920 / 1080, places=6)
        self.assertGreaterEqual(lon1 - lon0, 5.0)

    def test_vk_72_descend_window_runs_wide_to_tight(self):
        """VK-72: the descent starts on the wide window, ends on the tight one and shrinks monotonically."""
        wide, tight = (90.0, 130.0, -5.0, 30.0), (105.0, 110.0, 17.0, 21.0)
        self.assertEqual(descend_window(wide, tight, 0.0), wide)
        end = descend_window(wide, tight, 1.0)
        for a, b in zip(end, tight):
            self.assertAlmostEqual(a, b)
        widths = [descend_window(wide, tight, u / 10)[1] - descend_window(wide, tight, u / 10)[0] for u in range(11)]
        self.assertEqual(widths, sorted(widths, reverse=True))

    def test_vk_72_perspective_coeffs_map_corners(self):
        """VK-72: the tilt coefficients send the output corners back to the source corners (PIL wants output to input)."""
        src = [(0, 0), (100, 0), (100, 50), (0, 50)]
        dst = [(10, 0), (90, 0), (100, 50), (0, 50)]
        a, b, c, d, e, f, g, h = perspective_coeffs(dst, src)
        for (ox, oy), (sx, sy) in zip(dst, src):
            den = g * ox + h * oy + 1
            self.assertAlmostEqual((a * ox + b * oy + c) / den, sx, places=6)
            self.assertAlmostEqual((d * ox + e * oy + f) / den, sy, places=6)


class TestTracksAndZones(unittest.TestCase):
    def test_vk_72_tracks_normalised_with_kind_and_label(self):
        """VK-72: a track keeps its points, defaults to an arc between two points and a line for more, and names its label."""
        two, many = norm_tracks([{"points": [[107, 18], [108, 19]], "label": "A"}, {"points": [[1, 1], [2, 2], [3, 3]]}])
        self.assertEqual((two["kind"], two["label"]), ("arc", "A"))
        self.assertEqual(many["kind"], "line")

    def test_vk_72_track_needs_two_points(self):
        """VK-72: a track with one point is refused with a fix."""
        with self.assertRaises(VidkitError) as caught:
            norm_tracks([{"points": [[1, 1]]}])
        self.assertIn("fix:", str(caught.exception))

    def test_vk_72_track_kind_checked(self):
        """VK-72: an unknown track kind is refused."""
        with self.assertRaises(VidkitError):
            norm_tracks([{"points": [[1, 1], [2, 2]], "kind": "wiggle"}])

    def test_vk_72_zone_radius_required(self):
        """VK-72: a lit zone needs a positive radius."""
        self.assertEqual(norm_zones([{"lon": 107.0, "lat": 19.0, "radius_km": 60}])[0]["radius_km"], 60.0)
        with self.assertRaises(VidkitError):
            norm_zones([{"lon": 107.0, "lat": 19.0, "radius_km": 0}])


class TestGlassStyle(unittest.TestCase):
    def test_vk_72_glass_palette_and_tilt(self):
        """VK-72: the glass style is charcoal #0F1216 glass, ivory #E0D4BA route, bronze #D6A84E bloom, about 5 degrees of tilt."""
        s, t = GlassMapStyle(), Theme()
        self.assertEqual(s.sea_fill(t), (15, 18, 22))
        self.assertEqual(s.route(t), (224, 212, 186))
        self.assertEqual(s.bloom(), (214, 168, 78))
        self.assertAlmostEqual(s.tilt_degrees(), 5.0)
        self.assertIsNotNone(s.bevel())

    def test_vk_72_base_style_has_no_glass_finish(self):
        """VK-72: styles without the finish keep tilt 0, no bloom and no bevel, so older goldens do not move."""
        class _S(MapStyle):
            plate_fill = sea_fill = land_fill = coastline = ink = route = eyebrow = lambda self, theme: (0, 0, 0)
        self.assertEqual((_S().tilt_degrees(), _S().bloom(), _S().bevel()), (0.0, None, None))

    def test_vk_72_theme_accepts_glass(self):
        """VK-72: the theme names the glass look."""
        self.assertEqual(Theme(map_style="glass").map_style, "glass")


class TestChartTone(unittest.TestCase):
    def _white_chart(self) -> Picture:
        img = Image.new("RGBA", (100, 60), (250, 250, 250, 255))
        for x in range(10, 50):
            img.putpixel((x, 30), (10, 10, 10, 255))
        return Picture(img, (250, 250, 250))

    def test_vk_72_night_tone_turns_white_paper_dark_and_keeps_ink_light(self):
        """VK-72: night tone puts the printed ink in ivory on charcoal; every ink pixel is kept (the lines are not redrawn)."""
        out = ChartTone("night").apply(self._white_chart())
        self.assertEqual(out.image.size, (100, 60))
        self.assertLess(sum(out.image.getpixel((80, 5))[:3]), 150)
        self.assertGreater(sum(out.image.getpixel((20, 30))[:3]), 450)
        self.assertEqual(out.backdrop, out.image.getpixel((0, 0))[:3])

    def test_vk_72_dim_tone_scales_brightness(self):
        """VK-72: dim tone multiplies the picture, so white paper becomes mid grey and colours keep their order."""
        out = ChartTone("dim", dim=0.4).apply(self._white_chart())
        self.assertEqual(out.image.getpixel((80, 5))[:3], (100, 100, 100))

    def test_vk_72_cover_and_crop(self):
        """VK-72: crop keeps a fraction of the picture; cover paints a rectangle of the cropped picture with the cover colour."""
        out = ChartTone("none", crop=(0.0, 0.0, 0.5, 1.0), cover=[(0.0, 0.0, 0.5, 0.5)]).apply(self._white_chart())
        self.assertEqual(out.image.size, (50, 60))
        self.assertEqual(out.image.getpixel((5, 5))[:3], (15, 18, 22))
        self.assertEqual(out.image.getpixel((5, 50))[:3], (250, 250, 250))

    def test_vk_72_tone_mode_checked(self):
        """VK-72: an unknown mode is refused with a fix."""
        with self.assertRaises(VidkitError):
            ChartTone("sepia")

    def test_vk_72_covered_rects_are_listed(self):
        """VK-72: what was covered is readable afterwards, so a covered printed label is never silent."""
        self.assertEqual(ChartTone("none", cover=[(0.1, 0.1, 0.2, 0.2)]).covered, ((0.1, 0.1, 0.2, 0.2),))


if __name__ == "__main__":
    unittest.main()
