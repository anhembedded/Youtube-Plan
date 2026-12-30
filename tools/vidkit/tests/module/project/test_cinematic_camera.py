from dataclasses import replace
import unittest

from tests.fakes.doubles import make_ctx
from tests.module.project.test_comic_factories import scope
from vidkit.core import Composition, LinearEasing, PillowFrameBlender, VidkitError
from vidkit.project.impl.cinematic_continuity import check_cinematic_continuity, continuity_report
from vidkit.project.impl.cinematic_factory import CinematicFullbleedFactory
from vidkit.scene import Crossfade, Join, LayeredScene, SequentialScene, Slot


def make_layer(zoom_from, zoom_to, *, focal=0.5, pan=0, group="", render_seconds=4.0):
    item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [focal, 0.5],
            "grade": "none", "grain": 0, "vignette": 0, "letterbox_ratio": 0,
            "camera": {"move": "pan", "zoom_from": zoom_from, "zoom_to": zoom_to,
                       "easing": "linear", "continuity": group, "pan_x": pan}}
    return CinematicFullbleedFactory().make(
        item, replace(scope(), slot_seconds=4.0, render_seconds=render_seconds))


def sequence(first, second, join=Join(0)):
    size = (320, 180)
    left = LayeredScene("A", Composition(*size, 10, 4 + join.frames / 10), (first,))
    right = LayeredScene("B", Composition(*size, 10, 4), (second,))
    return SequentialScene("trial", Composition(*size, 10, 8), (left, right),
                           (Slot(0, 40), Slot(40, 40)), (join,), LinearEasing())


class TestCinematicCamera(unittest.TestCase):
    def test_linear_camera_finishes_in_slot_and_holds_through_dissolve(self):
        first = make_layer(1.0, 1.04, render_seconds=5.5)
        self.assertAlmostEqual(64 / first.crop_at(4, (320, 180)).width, 1.04)
        self.assertEqual(first.crop_at(4, (320, 180)), first.crop_at(5.4, (320, 180)))
        second = make_layer(1.04, 1.06)
        scene = sequence(first, second, Join(15, Crossfade(PillowFrameBlender())))
        expected = 40, 60, 90
        for time in (3.9, 4, 4.7, 5.4, 5.5):
            with self.subTest(time=time):
                self.assertEqual(scene.frame(time, make_ctx()).getpixel((160, 90))[:3], expected)

    def test_continuity_accepts_matching_crop_and_speed(self):
        first = make_layer(1.04, 1.05, focal=0.495, pan=0.01, group="master")
        second = make_layer(1.05, 1.06, focal=0.505, pan=0.01, group="master")
        check_cinematic_continuity(sequence(first, second))

    def test_continuity_detects_reset_and_reversal(self):
        first = make_layer(1.04, 1.05, focal=0.5, pan=0.02, group="master")
        second = make_layer(1.05, 1.04, focal=0.5, pan=0.02, group="master")
        with self.assertRaisesRegex(VidkitError, "crop jumps.*reverses"):
            check_cinematic_continuity(sequence(first, second))

    def test_legacy_undeclared_same_master_dissolve_allowed_but_reported(self):
        first = make_layer(1.06, 1.015, focal=0.5, pan=0.0, group="")
        second = make_layer(1.0, 1.055, focal=0.5, pan=0.0, group="")
        video = sequence(first, second, Join(15, Crossfade(PillowFrameBlender())))
        # Legacy invariant: undeclared dissolves on VP-906 must still build without raising.
        check_cinematic_continuity(video)
        report = continuity_report(video)
        self.assertGreaterEqual(report["reversals"], 1)
        self.assertGreaterEqual(report["boundary_jumps"], 1)
        self.assertGreater(report["max_jump"], 0.01)

    def test_offcenter_macro_push_depth_progress_stays_monotonic(self):
        item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [0.8, 0.5],
                "camera": {"move": "macro-push", "zoom_from": 1.0, "zoom_to": 1.12, "pan_x": 0.02, "easing": "linear"}}
        layer = CinematicFullbleedFactory().make(item, replace(scope(), slot_seconds=4.0, render_seconds=4.0))
        p_start = layer.camera_state_at(0.0, (320, 180))[6]
        p_mid = layer.camera_state_at(2.0, (320, 180))[6]
        p_end = layer.camera_state_at(4.0, (320, 180))[6]
        self.assertLess(p_start, p_mid)
        self.assertLess(p_mid, p_end)

    def test_camera_rejects_typo_and_ease_alias_loudly(self):
        for bad_key, expected in (("easng", "easing"), ("ease", "easing")):
            item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "camera": {bad_key: "linear"}}
            with self.subTest(bad_key=bad_key), self.assertRaises(VidkitError) as ctx:
                CinematicFullbleedFactory().make(item, replace(scope(), slot_seconds=4.0, render_seconds=4.0))
            self.assertIn(expected, str(ctx.exception.fix))

    def test_undeclared_continuity_findings_and_strict_mode(self):
        from vidkit.project.impl.cinematic_continuity import continuity_findings
        first = make_layer(1.06, 1.015, focal=0.5, pan=0.0, group="")
        second = make_layer(1.0, 1.055, focal=0.5, pan=0.0, group="")
        video = sequence(first, second, Join(15, Crossfade(PillowFrameBlender())))
        self.assertTrue(continuity_findings(video))
        with self.assertRaisesRegex(VidkitError, "cinematic continuity"):
            check_cinematic_continuity(video, strict=True)
