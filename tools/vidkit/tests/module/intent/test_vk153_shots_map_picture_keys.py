"""Module tests for the `shots` keys of maps and pictures (VK-153, EPIC-039G)."""
from __future__ import annotations

import unittest

from vidkit.core import VidkitError
from vidkit.intent import DefaultIntentExpander, expansion_to_dict, parse_intent_pack, parse_intent_scene, parse_video_registry

MAP = {"style": "plate", "look": "glass", "fill": True, "tilt": False, "label_scale": 1.35, "border_policy": "dashed", "subtitle_top": 0.78, "push": 0.06, "fig": ""}
PACK = {"map": MAP, "picture": {"backdrop": [10, 10, 10]}}
REGISTRY = {"pictures": {"VA-01": {"size": [2048, 1152]}}, "places": {"A": [106.66, 10.78], "B": [106.4, 10.55]}}


def _expand(shot: dict, pack: dict = PACK) -> dict:
    scene = parse_intent_scene({"name": "SC-1", "shots": [{"until": "end", **shot}]})
    return expansion_to_dict(DefaultIntentExpander().expand(scene, parse_intent_pack(pack), parse_video_registry(REGISTRY)))


class TestShotsMapAndPictureKeys(unittest.TestCase):
    """VK-153: `shots` says a map with its own span, a descent and timed tracks, and a picture with its backdrop and source."""

    def test_vk153_map_span_descent_and_trace(self):
        layer = _expand({"map": {"window": [105.5, 107.6, 10.0, 11.4], "places": ["A", "B"], "span": [-0.4, 12.4], "descend_from": [103.5, 109.2, 8.8, 12.8],
                                 "trace": [{"between": ["A", "B"], "span": [1.5, 6.0]}]}})["layers"][0]
        self.assertEqual((layer["span"], layer["descend_from"], layer["tracks"]), ([-0.4, 12.4], [103.5, 109.2, 8.8, 12.8], [{"points": [[106.66, 10.78], [106.4, 10.55]], "span": [1.5, 6.0]}]))
        self.assertIn("tracks", layer["map"]["layers"])
        self.assertNotIn("land_dataset", layer)           # absent in the pack: the map plate's own default applies
        self.assertNotIn("region_datasets", layer)

    def test_vk153_a_trace_between_unknown_places_is_refused_with_a_fix(self):
        with self.assertRaises(VidkitError) as caught:
            _expand({"map": {"window": [1, 2, 3, 4], "places": [], "trace": [{"between": ["A", "Z"], "span": [0, 1]}]}})
        self.assertTrue(caught.exception.fix and caught.exception.pointer)

    def test_vk153_picture_backdrop_comes_from_the_pack_unless_the_picture_sets_one(self):
        frame = {"id": "VA-01", "frame": [1024, 576, 2000, 1900]}
        self.assertEqual(_expand({"picture": frame})["layers"][0]["backdrop"], [10, 10, 10])
        own = _expand({"picture": {**frame, "backdrop": [18, 22, 26], "source": "A museum"}})["layers"][0]
        self.assertEqual((own["backdrop"], own["source"]), ([18, 22, 26], "A museum"))

    def test_vk153_bad_backdrop_or_source_is_refused(self):
        for bad in ({"backdrop": [1, 2]}, {"backdrop": [1, 2, 300]}, {"source": 5}):
            with self.assertRaises(VidkitError):
                _expand({"picture": {"id": "VA-01", "frame": [1, 1, 10, 10], **bad}})


if __name__ == "__main__":
    unittest.main()
