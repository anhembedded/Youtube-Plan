import unittest


class TestBracketDirection(unittest.TestCase):
    def test_a_bracket_measures_the_height_when_horizontal_is_false(self):
        """FX-04 (video 06): `"horizontal": false` makes the scale bracket vertical (it measured the width only, and the label of a height ran under the subtitles); without it the
        bracket stays horizontal."""
        from vidkit.project.impl.layer_factories import BracketFactory
        from vidkit.project.models.video_build import SceneScope

        class Seconds:
            def at(self, scene, moment):
                return float(moment) if not isinstance(moment, str) else 4.0
        from tests.fakes.doubles import make_picture
        from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep
        cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep())
        camera = cameras.build([CameraKey(0.0, CameraBox(32, 32, 40))], (64, 64), (90, 160))
        scope = SceneScope("SC-1", "", 4.0, (90, 160), {}, {"main": camera}, PaddedLanczosSampler(), PillowFrameBlender(), cameras, Seconds())
        for spec, expected in (({"fx": "FX-04", "camera": "main", "box": [10, 10, 50, 50], "label": "x"}, True), ({"fx": "FX-04", "camera": "main", "box": [10, 10, 50, 50], "label": "x",
                                                                                                                  "horizontal": False}, False)):
            self.assertEqual(BracketFactory().make(spec, scope)._horizontal, expected)


if __name__ == "__main__":
    unittest.main()
