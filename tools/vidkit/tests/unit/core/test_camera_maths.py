import unittest

from vidkit.core import (CameraBox, CameraKey, Crop, CropKey, FixedPointCropPath, FocusCropPlanner, PlannedCameraFactory, SmoothStep, VidkitError)

# Expected numbers were computed once with the old render_lib.py (rect_of, wide, move) on a 3400 x 4800 picture, 1080 x 1920 frames.
IMG = (3400, 4800)
FULL, SQUARE = (1080, 1920), (1080, 960)
PLANNER = FocusCropPlanner(860 / 1920, 1920)


class TestFocusCropPlanner(unittest.TestCase):
    def test_crop_planner_matches_old_rect_of_on_sample_boxes(self):
        """VK-06: small box, box at the picture edge, box larger than the picture (whole picture stays in the frame)."""
        cases = [((1700, 2400, 1800), (1193.75, 1593.75, 1012.5)), ((300, 4700, 900), (46.875, 3900.0, 506.25)),
                 ((3300, 200, 600), (3062.5, 0, 337.5)), ((1700, 2400, 6000), (12.5, -287.5, 3375.0)),
                 ((1700, 2400, 5200), (237.5, 0, 2925.0))]
        for box, expected in cases:
            c = PLANNER.plan(CameraBox(*box), IMG, FULL)
            for got, want in zip((c.left, c.top, c.width), expected):
                self.assertAlmostEqual(got, want, places=9, msg=str(box))

    def test_planner_uses_half_height_when_frame_is_not_reference_height(self):
        """The focus line applies only to a frame of the reference height; any other frame (a half-height one) centres the focal point."""
        c = PLANNER.plan(CameraBox(1700, 2400, 1800), IMG, SQUARE)
        self.assertEqual((c.left, c.top, c.width), (687.5, 1500.0, 2025.0))

    def test_whole_image_matches_old_wide(self):
        b = PLANNER.whole_image(IMG, FULL)
        self.assertEqual((b.cx, b.cy, b.height), (1700.0, 2085.185185185185, 6044.444444444444))
        b = PLANNER.whole_image(IMG, FULL, push=0.04)
        self.assertAlmostEqual(b.cy, 2097.2934472934476, places=9)
        self.assertAlmostEqual(b.height, 5811.965811965812, places=9)

    def test_planner_rejects_non_positive_sizes(self):
        with self.assertRaises(ValueError):
            PLANNER.plan(CameraBox(1, 1, 1), (0, 10), FULL)


def path(keys):
    return FixedPointCropPath([CropKey(t, Crop(*c)) for t, c in keys], SmoothStep())


class TestFixedPointCropPath(unittest.TestCase):
    A, B = (1193.75, 1593.75, 1012.5), (3062.5, 0, 337.5)

    def test_crop_path_zooms_about_a_fixed_point_like_the_old_move(self):
        p = path([(0.0, self.A), (2.0, self.B)])
        for t, want in ((0.5, (1635.8952146602805, 1216.6696329820352, 852.7953739688619)), (1.0, (2378.4900266778304, 583.3529872814491, 584.567147554496)),
                        (1.5, (2887.51780086662, 149.23231029769863, 400.7042725966723))):
            c = p.crop_at(t)
            for got, w in zip((c.left, c.top, c.width), want):
                self.assertAlmostEqual(got, w, places=9)

    def test_crop_path_pans_when_same_size(self):
        c = path([(0.0, (0, 0, 100)), (2.0, (40, 10, 100))]).crop_at(1.0)
        self.assertEqual((c.left, c.top, c.width), (20.0, 5.0, 100))

    def test_crop_path_holds_before_first_and_after_last_key(self):
        p = path([(1.0, self.A), (2.0, self.B)])
        self.assertEqual(p.crop_at(0.0), Crop(*self.A))
        self.assertEqual(p.crop_at(9.0), Crop(*self.B))

    def test_crop_path_equal_key_times_keep_the_old_move_behaviour(self):
        """VK-30 parity: at the exact time of two equal keys the earlier one; just after, the later one (the old move did the same)."""
        p = path([(0.0, (0, 0, 100)), (2.0, (50, 0, 100)), (2.0, (300, 700, 50)), (3.0, (300, 700, 50))])
        self.assertEqual(p.crop_at(2.0), Crop(50, 0, 100))
        self.assertEqual(p.crop_at(2.0001), Crop(300, 700, 50))
        self.assertEqual(p.crop_at(3.5), Crop(300, 700, 50))

    def test_crop_path_with_a_clamped_end_crop_travels_straight_without_a_kink(self):
        """VK-06: every point of the picture moves along one straight line, even when the end crop was clamped at the picture edge."""
        p = path([(0.0, self.A), (2.0, self.B)])                       # B is clamped at the top and right edge
        for point in ((2000.0, 800.0), (3000.0, 100.0), (1500.0, 2500.0)):
            pts = []
            for i in range(21):
                c = p.crop_at(2.0 * i / 20)
                pts.append(((point[0] - c.left) / c.width * 1080, (point[1] - c.top) / c.width * 1080))
            (x0, y0), (x1, y1) = pts[0], pts[-1]
            for x, y in pts[1:-1]:
                cross = (x1 - x0) * (y - y0) - (y1 - y0) * (x - x0)
                self.assertLess(abs(cross), 1e-6 * max(1.0, abs(x1 - x0) * abs(y1 - y0)), (point, x, y))

    def test_rect_inside_both_key_crops_stays_in_frame_at_every_t(self):
        """VK-06: a rectangle inside the first and the last crop is inside the crop at every time between (a spotlight keeps its target)."""
        a, b = (100.0, 100.0, 400.0), (200.0, 300.0, 200.0)
        rect = (220.0, 320.0, 280.0, 380.0)                           # inside both crops (crop height = width, a 1:1 frame)
        p = path([(0.0, a), (1.0, b)])
        for i in range(101):
            c = p.crop_at(i / 100)
            self.assertTrue(c.left <= rect[0] and rect[2] <= c.left + c.width and c.top <= rect[1] and rect[3] <= c.top + c.width, i)

    def test_crop_path_rejects_empty_and_unsorted_keys(self):
        for keys in ([], [(2.0, self.A), (1.0, self.B)]):
            with self.assertRaises(VidkitError):
                path(keys)


class TestPlannedCameraFactory(unittest.TestCase):
    def test_planned_camera_clamps_every_key_before_moving(self):
        """The move runs between clamped crops (the old move), not between raw boxes: the end crop is exactly rect_of's clamped crop."""
        cam = PlannedCameraFactory(PLANNER, SmoothStep()).build([CameraKey(0.0, CameraBox(1700, 2400, 1800)), CameraKey(2.0, CameraBox(3300, 200, 600))], IMG, FULL)
        end = cam.crop_at(2.0)
        for got, want in zip((end.left, end.top, end.width), (3062.5, 0, 337.5)):
            self.assertAlmostEqual(got, want, places=9)

    def test_camera_factory_rejects_no_keys_and_unsorted_keys(self):
        f = PlannedCameraFactory(PLANNER, SmoothStep())
        with self.assertRaises(VidkitError):
            f.build([], IMG, FULL)
        with self.assertRaises(VidkitError):
            f.build([CameraKey(2.0, CameraBox(1, 1, 1)), CameraKey(1.0, CameraBox(1, 1, 1))], IMG, FULL)

    def test_transform_at_maps_the_crop_onto_the_frame(self):
        """VK-06: the crop's corner goes to (0, 0) and its width to the frame width."""
        cam = PlannedCameraFactory(PLANNER, SmoothStep()).build([CameraKey(0.0, CameraBox(1700, 2400, 1800))], IMG, FULL)
        c, t = cam.crop_at(0.0), cam.transform_at(0.0)
        self.assertEqual(t.apply_point(c.left, c.top), (0.0, 0.0))
        self.assertAlmostEqual(t.apply_point(c.left + c.width, c.top)[0], 1080)

    def test_camera_gives_the_same_answer_whatever_was_asked_before(self):
        """VK-06: two layers sharing a camera ask in any order; the answer for a time depends on the time alone."""
        cam = PlannedCameraFactory(PLANNER, SmoothStep()).build([CameraKey(0.0, CameraBox(1700, 2400, 1800)), CameraKey(2.0, CameraBox(3300, 200, 600))], IMG, FULL)
        forward = [cam.transform_at(t / 10) for t in range(21)]
        backward = [cam.transform_at(t / 10) for t in range(20, -1, -1)][::-1]
        self.assertEqual(forward, backward)
