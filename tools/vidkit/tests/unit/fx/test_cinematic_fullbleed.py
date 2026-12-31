import unittest

from vidkit.fx import CinematicFullbleed, CinematicTypography, effective_grain, zoom_cap
from vidkit.fx.impl.cinematic_fullbleed import GRADES, camera_ease


class FakePicture:
    size = (2048, 1152)


class FakeSampler:
    def sample(self, picture, crop, frame_size):  # pragma: no cover - not drawn here
        raise AssertionError


def layer(move="pan", zoom_from=1.18, zoom_to=1.18, grain=5):
    return CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(), focal=(0.5, 0.38),
                              camera={"move": move, "zoom_from": zoom_from, "zoom_to": zoom_to, "pan_x": 0.045},
                              foreground="sun-dust", grain=grain, letterbox_ratio=0.0704)


class TestSkinSafeCaps(unittest.TestCase):
    def test_face_moves_never_magnify_past_the_skin_cap(self):
        for move in ("establishing-push", "profile-drift", "pan", "memory-pull", "pull-back"):
            self.assertLessEqual(zoom_cap(move), 1.14, move)
        self.assertLessEqual(zoom_cap("quiet-hold"), 1.04)
        self.assertLessEqual(zoom_cap("ending-hold"), 1.06)
        self.assertLessEqual(zoom_cap("macro-push"), 1.20)  # objects only, never a face
        self.assertEqual(CinematicFullbleed.zoom_range("memory-pull", 1.18, 1.05), (1.14, 1.05))
        self.assertEqual(CinematicFullbleed.zoom_range("pan", 1.18, 1.18), (1.14, 1.14))

    def test_legacy_ffmpeg_grain_strength_is_capped_to_a_whisper(self):
        self.assertEqual(effective_grain(5), 0.015)
        self.assertEqual(effective_grain(0.01), 0.01)
        self.assertEqual(effective_grain(-1), 0.0)
        self.assertIn("grain=0.015", layer().detail)

    def test_crop_keeps_the_focal_point_and_capped_magnification(self):
        crop = layer().crop_at(2.0, (854, 480))
        self.assertGreaterEqual(crop.width, 2048 / 1.14 - 1)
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

    def test_through_ease_keeps_velocity_at_joins_and_never_reverses(self):
        xs = [camera_ease(i / 100) for i in range(101)]
        self.assertTrue(all(b > a for a, b in zip(xs, xs[1:])))
        first_step = xs[1] - xs[0]
        mid_step = xs[51] - xs[50]
        self.assertGreater(first_step, 0.004)  # ~65% of linear, not smoothstep's stop
        self.assertGreater(mid_step, first_step)
        item = CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(),
                                  camera={"move": "pan", "zoom_from": 1.0, "zoom_to": 1.04,
                                          "easing": "through"})
        self.assertGreater(item.camera_progress(0.1), 0.0)
        self.assertLess(item.camera_progress(0.1), 0.025)  # eased, not linear

    def test_focal_path_reframes_inside_one_master(self):
        item = CinematicFullbleed(FakePicture(), (0.0, 10.0), "", FakeSampler(),
                                  focal=(0.5, 0.5), focal_from=(0.35, 0.4), focal_to=(0.65, 0.6),
                                  camera={"move": "profile-drift", "zoom_from": 1.03,
                                          "zoom_to": 1.03, "easing": "linear"})
        start = item.crop_at(0.0, (854, 480))
        mid = item.crop_at(5.0, (854, 480))
        end = item.crop_at(10.0, (854, 480))
        self.assertLess(start.left, mid.left)
        self.assertLess(mid.left, end.left)
        self.assertLess(start.top, end.top)

    def test_location_grades_are_known_and_unknown_grade_is_rejected(self):
        for grade in (*(k for k, _ in GRADES), "none"):
            item = CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(), grade=grade)
            self.assertIn(f"grade={grade}", item.detail)
        from vidkit.core import VidkitError
        with self.assertRaises(VidkitError):
            CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(), grade="teal-orange")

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
