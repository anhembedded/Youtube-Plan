"""VK-97: a stop label of a motion map over the map's own title, compass or legend is a lint finding."""
import unittest

from tests.fakes.doubles import FakeFontSource, RecordingReporter
from vidkit.core import Composition, Ctx, PillowCanvasFactory, PillowTextRenderer, Theme
from vidkit.fx import FootageLayer
from vidkit.qa import TextOverlapRule
from vidkit.scene import LayeredScene


class _Clip:
    size, fps, frames = (100, 100), 10.0, 20

    def __init__(self, *boxes):
        self._boxes = tuple({"id": i, "box": b} for i, b in boxes)

    def layout_boxes(self):
        return self._boxes


class TestMapChromeOverlap(unittest.TestCase):
    def findings(self, *boxes):
        layer = FootageLayer(_Clip(*boxes), None, "NASA", (0.0, 2.0))
        scene = LayeredScene("SC-21", Composition(100, 100, 10, 2.0), (layer,))
        ctx = Ctx(Theme(), FakeFontSource(), RecordingReporter(), PillowTextRenderer(), PillowCanvasFactory())
        return TextOverlapRule(ctx).check(scene)

    def test_regression_a_stop_label_over_the_map_title_is_reported_by_lint(self):
        """VK-97: VP-022 SC-21 (video of 2026-11-29): a stop label sat by the title cartouche and no rule looked at the two."""
        found = self.findings(("title_cartouche", [0.0, 0.0, 0.4, 0.2]), ("stop_nara", [0.3, 0.1, 0.6, 0.3]))
        self.assertEqual([(f.code, f.scene, f.severity) for f in found], [("LINT-OVERLAP", "SC-21", "warning")])
        self.assertIn("stop_nara", found[0].message)

    def test_two_maps_of_one_scene_are_each_reported(self):
        """VK-97: the same label name on a second map of the scene is its own finding."""
        boxes = (("title_cartouche", [0.0, 0.0, 0.4, 0.2]), ("stop_nara", [0.3, 0.1, 0.6, 0.3]))
        layers = tuple(FootageLayer(_Clip(*boxes), None, "NASA", (0.0, 2.0)) for _ in range(2))
        ctx = Ctx(Theme(), FakeFontSource(), RecordingReporter(), PillowTextRenderer(), PillowCanvasFactory())
        found = TextOverlapRule(ctx).check(LayeredScene("SC-1", Composition(100, 100, 10, 2.0), layers))
        self.assertEqual(len(found), 2)

    def test_labels_clear_of_the_furniture_and_furniture_alone_pass(self):
        """VK-97: boxes that do not meet, and furniture that meets furniture, are not findings."""
        self.assertEqual(self.findings(("title_cartouche", [0.0, 0.0, 0.4, 0.2]), ("compass_scale", [0.3, 0.1, 0.6, 0.3]), ("stop_a", [0.5, 0.5, 0.7, 0.6])), [])


if __name__ == "__main__":
    unittest.main()
