import unittest

from vidkit.fx import CinematicFullbleed, CinematicTypography, effective_grain, zoom_cap


class FakePicture:
    size = (2048, 1152)


class FakeSampler:
    def sample(self, picture, crop, frame_size):  # pragma: no cover - not drawn here
        raise AssertionError


def layer(move="pan", zoom_from=1.09, zoom_to=1.09, grain=5):
    return CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(), focal=(0.5, 0.38),
                              camera={"move": move, "zoom_from": zoom_from, "zoom_to": zoom_to, "pan_x": 0.045},
                              foreground="sun-dust", grain=grain, letterbox_ratio=0.0704)


class TestSkinSafeCaps(unittest.TestCase):
    def test_face_moves_never_magnify_past_the_skin_cap(self):
        for move in ("establishing-push", "profile-drift", "pan", "memory-pull", "pull-back"):
            self.assertLessEqual(zoom_cap(move), 1.06, move)
        self.assertLessEqual(zoom_cap("quiet-hold"), 1.04)
        self.assertLessEqual(zoom_cap("ending-hold"), 1.05)
        self.assertLessEqual(zoom_cap("macro-push"), 1.12)  # objects only, never a face
        self.assertEqual(CinematicFullbleed.zoom_range("memory-pull", 1.13, 1.05), (1.06, 1.05))
        self.assertEqual(CinematicFullbleed.zoom_range("pan", 1.09, 1.09), (1.06, 1.06))

    def test_legacy_ffmpeg_grain_strength_is_capped_to_a_whisper(self):
        self.assertEqual(effective_grain(5), 0.015)
        self.assertEqual(effective_grain(0.01), 0.01)
        self.assertEqual(effective_grain(-1), 0.0)
        self.assertIn("grain=0.015", layer().detail)

    def test_crop_keeps_the_focal_point_and_capped_magnification(self):
        crop = layer().crop_at(2.0, (854, 480))
        self.assertGreaterEqual(crop.width, 2048 / 1.06 - 1)
        self.assertLessEqual(crop.left, 0.5 * 2048)
        self.assertGreaterEqual(crop.left + crop.width, 0.5 * 2048)


class TestContinuousCamera(unittest.TestCase):
    def test_linear_camera_has_constant_speed_at_clip_boundary(self):
        def make(span, start, end):
            return CinematicFullbleed(FakePicture(), span, "", FakeSampler(),
                                      camera={"move": "pan", "zoom_from": start,
                                              "zoom_to": end, "easing": "linear"})

        first = make((0.0, 4.0), 1.0, 1.02)
        second = make((4.0, 8.0), 1.02, 1.04)
        def zoom(camera, time):
            return 2048 / camera.crop_at(time, (2048, 1152)).width

        self.assertAlmostEqual(zoom(first, 4.0), zoom(second, 4.0), places=8)
        before = zoom(first, 4.0) - zoom(first, 3.9)
        after = zoom(second, 4.1) - zoom(second, 4.0)
        self.assertAlmostEqual(before, after, places=8)
        self.assertAlmostEqual(zoom(first, 1.0), 1.005, places=8)

    def test_unknown_easing_is_rejected(self):
        from vidkit.core import VidkitError
        with self.assertRaises(VidkitError):
            CinematicFullbleed(FakePicture(), (0, 1), "", FakeSampler(),
                               camera={"easing": "typo"})


class TestTypographyClock(unittest.TestCase):
    def test_a_split_part_fades_on_the_overlay_clock_not_the_scene_clock(self):
        whole = CinematicTypography((0.0, 4.0), "CHƯƠNG HAI", kicker="x")
        part = CinematicTypography((10.0, 11.0), "CHƯƠNG HAI", kicker="x", span_offset=3.0, total_seconds=4.0)
        self.assertAlmostEqual(part.amount(10.5), whole.amount(3.5), places=6)
        self.assertLess(part.amount(11.0), 0.05)


if __name__ == "__main__":
    unittest.main()
