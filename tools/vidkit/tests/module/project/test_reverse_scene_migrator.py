"""Module tests for `video-scenes-migrate` (VK-153, D-205 section 3.3)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.intent import DefaultIntentExpander, expansion_to_dict, parse_intent_pack, parse_intent_scene, parse_video_registry
from vidkit.project import main
from vidkit.core import CameraBox, CameraKey, VidkitError
from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
from vidkit.project.impl.reverse_scene_migrator import ReverseSceneMigrator
from vidkit.project.impl.video_scenes_migrate_cli import infer_pack_and_registry

PACK = {"credit": {"y": 0.045, "x": 0.035, "size": 24, "country": "VN"}, "card": {"y": 0.76, "size": 34, "column": [0.14, 0.86], "opacity": 0.94, "panel": True}}
REGISTRY = {"pictures": {"VA-01": {"size": [2048, 1152]}}, "credits": {"Photo credit": {"category": "photo", "badge": "", "text": "Photo credit"}}}
SHOTS = {"name": "SC-1", "shots": [{"until": "end", "picture": {"id": "VA-01", "frame": [1024, 576, 2000, 1900]}, "card": ["A", "B"], "credit": "Photo credit"}]}


def _expand(scene: dict) -> dict:
    return expansion_to_dict(DefaultIntentExpander().expand(parse_intent_scene(scene), parse_intent_pack(PACK), parse_video_registry(REGISTRY)))


class TestReverseSceneMigrator(unittest.TestCase):
    """VK-153: a scene is rewritten as shots only when it expands back to the same scene."""

    def test_round_trip_is_proven(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        new, why = ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertEqual(why, "")
        self.assertEqual(new["shots"][0]["picture"]["frame"], [1024.0, 576.0, 2000.0, 1900.0])
        self.assertLess(ReverseSceneMigrator.keys_of(new), ReverseSceneMigrator.keys_of(old))

    def test_vk153_camera_keys_and_easing_round_trip(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        old["cameras"]["SC-1_s1"]["ease"] = "smooth"
        old["cameras"]["SC-1_s1"]["keys"].insert(1, {"t": 1, "x": 1000, "y": 550, "w": 1950})
        new, why = ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertEqual(why, "")
        self.assertEqual(_expand(new)["cameras"]["SC-1_s1"], old["cameras"]["SC-1_s1"])

    def test_vk153_explicit_key_times_are_preserved(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        old["cameras"]["SC-1_s1"]["keys"][0]["t"] = 1
        old["cameras"]["SC-1_s1"]["keys"][1]["t"] = 3
        new, why = ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertIsNotNone(new, why)
        self.assertEqual(_expand(new)["cameras"], old["cameras"])

    def test_vk153_multiple_overlays_keep_their_camera_paths(self):
        registry = {**REGISTRY, "pictures": {**REGISTRY["pictures"], "VA-02": {"size": [2048, 1152]}}}
        old = _expand(SHOTS)
        old.pop("shots", None)
        old["cameras"]["front"] = {"picture": "VA-02", "ease": "smooth", "keys": [{"t": 0, "x": 1024, "y": 576, "w": 1800}, {"t": 3, "x": 900, "y": 576, "w": 1600}]}
        old["layers"].insert(1, {"fx": "FX-02", "camera": "front", "picture": "VA-02", "span": [0, "end"], "transparent": True})
        old["cameras"]["front2"] = {"picture": "VA-02", "keys": [{"t": 0, "x": 800, "y": 500, "w": 1000}]}
        old["layers"].insert(2, {"fx": "FX-02", "camera": "front2", "picture": "VA-02", "span": [0, "end"], "transparent": True})
        new, why = ReverseSceneMigrator().migrate(old, PACK, registry)
        self.assertIsNotNone(new, why)
        built = expansion_to_dict(DefaultIntentExpander().expand(parse_intent_scene(new), parse_intent_pack(PACK), parse_video_registry(registry)))
        self.assertEqual(built["cameras"]["SC-1_s1_over1"], old["cameras"]["front"])
        self.assertEqual(built["cameras"]["SC-1_s1_over2"], old["cameras"]["front2"])

    def test_vk153_invalid_overlay_reports_error(self):
        for over in ([{"id": "VA-01"}], [{"id": "VA-01", "frame": None}], [{"id": "VA-01", "keys": [], "unitts": "ratio"}]):
            scene = {"name": "SC-1", "shots": [{"until": "end", "over": over}]}
            with self.assertRaises(VidkitError):
                _expand(scene)

    def test_vk150_ratio_camera_units_survive_migration(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        old["cameras"]["SC-1_s1"]["units"] = "ratio"
        for key in old["cameras"]["SC-1_s1"]["keys"]:
            key["x"], key["y"], key["w"] = key["x"] / 2048, key["y"] / 1152, key["w"] / 2048
        new, why = ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertIsNotNone(new, why)
        self.assertEqual(_expand(new)["cameras"], old["cameras"])

    def test_vk150_ratio_rejects_named_move_curve_and_extreme_width(self):
        for picture in ({"id": "VA-01", "units": "ratio", "move": "push"},
                        {"id": "VA-01", "units": "ratio", "ease": "curve", "frame": [0.5, 0.5, 1, 1]},
                        {"id": "VA-01", "units": "ratio", "frame": [0.5, 0.5, 1200, 1]}):
            scene = {"name": "SC-1", "shots": [{"until": "end", "picture": picture}]}
            with self.assertRaises(VidkitError):
                _expand(scene)

    def test_vk153_invalid_camera_keys_report_pointer(self):
        for keys in (None, [None], [{}], [{"t": {"say": "hi", "plus": "oops"}, "x": 1, "y": 1, "w": 10}],
                     [{"t": {"say": ""}, "x": 1, "y": 1, "w": 10}], [{"t": {"say": "—"}, "x": 1, "y": 1, "w": 10}], [{"t": 0, "x": 10**309, "y": 1, "w": 10}]):
            scene = {"name": "SC-1", "shots": [{"until": "end", "picture": {"id": "VA-01", "keys": keys}}]}
            with self.assertRaises(VidkitError) as caught:
                _expand(scene)
            self.assertTrue(caught.exception.pointer.endswith("/picture/keys"))

        for field, value in (("ease", "invalid"), ("through", "oops")):
            scene = {"name": "SC-1", "shots": [{"until": "end", "picture": {"id": "VA-01", "frame": [1, 1, 10, 9], field: value}}]}
            with self.assertRaises(VidkitError) as caught:
                _expand(scene)
            self.assertTrue(caught.exception.pointer.endswith("/picture/" + field))

    def test_vk153_through_cannot_extend_camera_to_negative_width(self):
        keys = [CameraKey(0, CameraBox(1, 1, 1500)), CameraKey(1, CameraBox(1, 1, 300))]
        with self.assertRaises(VidkitError) as caught:
            ProjectSceneBuilder._carry_on(keys, 1)
        self.assertIn("through", caught.exception.message)
        self.assertTrue(caught.exception.fix)

    def test_unknown_effect_and_parallax_are_listed_not_guessed(self):
        sc = {"name": "S", "layers": [{"fx": "FX-05", "span": [0, "end"]}]}
        self.assertIn("no intent form", ReverseSceneMigrator().migrate(sc, PACK, REGISTRY)[1])

    def test_vk153_a_map_with_trace_span_and_descent_round_trips(self):
        """EPIC-039G: FX-08 with `descend_from`, a timed straight track and its own span is said as a map shot, and only when it expands back the same."""
        pack = {**PACK, "map": {"style": "plate", "look": "glass", "fill": True, "tilt": False, "label_scale": 1.35, "border_policy": "dashed", "subtitle_top": 0.78, "push": 0.06, "fig": ""}}
        reg = {**REGISTRY, "places": {"A": [106.66, 10.78], "B": [106.4, 10.55]}}
        layer = {"fx": "FX-08", "style": "plate", "look": "glass", "fill": True, "tilt": False, "label_scale": 1.35, "border_policy": "dashed", "subtitle_top": 0.78,
                 "span": [-0.4, 12.4], "window": [105.5, 107.6, 10.0, 11.4],
                 "places": [{"name": "A", "lon": 106.66, "lat": 10.78, "side": "right", "tier": "major"}, {"name": "B", "lon": 106.4, "lat": 10.55, "side": "right", "tier": "major"}],
                 "push": 0.06, "fig": "", "footer": "F", "map": {"layers": ["coast", "dashed_borders", "places", "tracks"], "names": ["A", "B"]},
                 "descend_from": [103.5, 109.2, 8.8, 12.8], "tracks": [{"points": [[106.66, 10.78], [106.4, 10.55]], "span": [1.5, 6.0]}]}
        new, why = ReverseSceneMigrator().migrate({"name": "S", "layers": [layer], "cameras": {}}, pack, reg)
        self.assertEqual(why, "")
        self.assertEqual(new["shots"][0]["map"]["trace"], [{"between": ["A", "B"], "span": [1.5, 6.0]}])
        odd = {**layer, "tracks": [{"points": [[1, 2], [3, 4]], "span": [1, 2]}]}       # an end that is not a listed place stays as layers
        self.assertIsNone(ReverseSceneMigrator().migrate({"name": "S", "layers": [odd], "cameras": {}}, pack, reg)[0])

    def test_vk153_picture_backdrop_and_source_round_trip(self):
        """EPIC-039G: a base picture with `backdrop` (pack default or its own) and `source` is said in shots and expands back the same."""
        pack = {**PACK, "picture": {"backdrop": [10, 10, 10]}}
        cam = {"picture": "VA-01", "keys": [{"t": 0, "x": 1024, "y": 576, "w": 2000}, {"t": "end", "x": 1024, "y": 576, "w": 1900}]}
        base = {"fx": "FX-02", "camera": "c", "picture": "VA-01", "span": [0, "end"]}
        for extra, has_backdrop in (({"backdrop": [10, 10, 10]}, False), ({"backdrop": [18, 22, 26], "source": "A museum"}, True), ({"source": "A museum"}, None)):
            sc = {"name": "S", "cameras": {"c": cam}, "layers": [{**base, **extra}]}
            new, why = ReverseSceneMigrator().migrate(sc, pack, REGISTRY)
            if has_backdrop is None:
                self.assertIsNone(new, "the pack default would add a backdrop the original does not have")
                continue
            self.assertEqual(why, "")
            self.assertEqual("backdrop" in new["shots"][0]["picture"], has_backdrop)
        over = {"fx": "FX-02", "camera": "o", "picture": "VA-01", "span": [0, "end"], "transparent": True, "source": "x"}
        sc = {"name": "S", "cameras": {"c": cam, "o": cam}, "layers": [base, over]}
        self.assertIn("overlay", ReverseSceneMigrator().migrate(sc, pack, REGISTRY)[1])

    def test_the_input_scene_is_not_changed(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        before = json.dumps(old, sort_keys=True)
        ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertEqual(before, json.dumps(old, sort_keys=True))

    def test_vk153_localized_defaults_are_not_lost_in_migration(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        for defaults in ({"fx": {"FX-02": {"source": "Required attribution"}}},
                         {"$lang": {"en": {"fx": {"FX-02": {"source": "Required attribution"}}}}}):
            new, reason = ReverseSceneMigrator().migrate(old, {**PACK, "defaults": defaults}, REGISTRY)
            self.assertIsNone(new)
            self.assertIn("pack.defaults", reason)
        self.assertIsNone(ReverseSceneMigrator().migrate(old, {"$lang": {"en": PACK}}, REGISTRY)[0])

    def test_vk153_credit_country_can_be_absent(self):
        pack = {**PACK, "credit": {k: v for k, v in PACK["credit"].items() if k != "country"}}
        expanded = expansion_to_dict(DefaultIntentExpander().expand(parse_intent_scene(SHOTS), parse_intent_pack(pack), parse_video_registry(REGISTRY)))
        self.assertNotIn("country", next(layer for layer in expanded["layers"] if layer["fx"] == "FX-19"))
        expanded.pop("shots", None)
        migrated, why = ReverseSceneMigrator().migrate(expanded, pack, REGISTRY)
        self.assertIsNotNone(migrated, why)

    def test_vk153_credit_can_preserve_panel_edge_and_span(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        credit = next(layer for layer in old["layers"] if layer["fx"] == "FX-19")
        credit.update(edge=0.0, panel=False, span=[-0.3, 12.3])
        new, why = ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertIsNotNone(new, why)
        self.assertEqual(next(layer for layer in _expand(new)["layers"] if layer["fx"] == "FX-19"), credit)

    def test_vk153_card_can_preserve_line_styles_and_layout(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        card = next(layer for layer in old["layers"] if layer["fx"] == "FX-07")
        card.update(span=[1.5, 16], y=0.19, column=[0.61, 0.95], opacity=1.0,
                    lines=[{"text": "A", "style": "accent"}, {"text": "B", "style": "body"}])
        new, why = ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertIsNotNone(new, why)
        self.assertEqual(next(layer for layer in _expand(new)["layers"] if layer["fx"] == "FX-07"), card)

    def test_vk153_card_object_rejects_invalid_data(self):
        for card in ({"lines": None}, {"lines": [{}]}, {"lines": [{"text": "A"}], "span": None},
                     {"lines": [{"text": "A"}], "panel": "false"}, {"lines": [{"text": "A"}], "column": [1]},
                     {"lines": [{"text": "A"}], "y": 1e308}, {"lines": [{"text": "A"}], "size": 0}):
            scene = {"name": "SC-1", "shots": [{"until": "end", "card": card}]}
            with self.assertRaises(VidkitError):
                _expand(scene)
        scene = {"name": "SC-1", "shots": [{"until": "end", "card": {"lines": [{"text": "A"}]}}]}
        with self.assertRaises(VidkitError):
            DefaultIntentExpander().expand(parse_intent_scene(scene), parse_intent_pack({**PACK, "card": {**PACK["card"], "y": 1e308}}), parse_video_registry(REGISTRY))

    def test_vk153_legacy_card_accepts_tuple_line_styles(self):
        pack = {**PACK, "card": {**PACK["card"], "line_styles": ("title", "body")}}
        result = DefaultIntentExpander().expand(parse_intent_scene(SHOTS), parse_intent_pack(pack), parse_video_registry(REGISTRY))
        self.assertTrue(expansion_to_dict(result)["layers"])

    def test_vk153_invalid_credit_overrides_are_reported(self):
        for override in ({"span": None}, {"span": [0, {"say": ""}]}, {"edge": "bad"}, {"panel": "false"}):
            scene = {"name": "SC-1", "shots": [{"until": "end", "credit": {"id": "Photo credit", **override}}]}
            with self.assertRaises(VidkitError):
                _expand(scene)

    def test_new_effect_names_still_infer_the_card_and_credit_pack_defaults(self):
        """VK-149, VK-153, N6: canonical effect names retain the pack metadata required for reverse migration."""
        scenes = [{"layers": [{"fx": "info-card", "y": 0.8, "size": 30},
                               {"fx": "source-tag", "text": "Credit", "x": 0.1, "country": "VN"}]}]
        pack, registry = infer_pack_and_registry(scenes, {"pack": {}, "registry": {}}, Path("images"))
        self.assertEqual(pack["card"], {"y": 0.8, "size": 30})
        self.assertEqual(pack["credit"], {"x": 0.1, "country": "VN"})
        self.assertIn("Credit", registry["credits"])

    def test_command_reports_without_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "images").mkdir()
            Image.new("RGB", (2048, 1152)).save(root / "images" / "a.png")
            old = _expand(SHOTS)
            old.pop("shots", None)
            (root / "project.json").write_text(json.dumps({"inputs": {"scenes": "scenes.json", "images": "images"}}), encoding="utf-8")
            text = json.dumps({"pictures": {"VA-01": "a.png"}, "pack": PACK, "registry": {"credits": REGISTRY["credits"]}, "scenes": [old]})
            (root / "scenes.json").write_text(text, encoding="utf-8")
            self.assertEqual(main(["video-scenes-migrate", str(root)]), 0)
            self.assertEqual((root / "scenes.json").read_text(encoding="utf-8"), text)
            self.assertEqual(main(["video-scenes-migrate", str(root), "--write"]), 0)
            written = json.loads((root / "scenes.json").read_text(encoding="utf-8"))
            self.assertIn("shots", written["scenes"][0])
            self.assertTrue((root / "scenes.json.before-migrate").exists())

    def test_vk153_command_refuses_localized_registry_and_template_siblings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "project.json").write_text(json.dumps({"inputs": {"scenes": "scenes.json"}}))
            old = _expand(SHOTS)
            old.pop("shots", None)
            for extra in ({"registry": {"$lang": {"en": REGISTRY}}},
                          {"scenes": [old, {"name": "SC-2", "template": "t"}]},
                          {"scenes": [old, {"include": "../outside.json"}]}):
                data = {"scenes": [old], "pack": PACK, "registry": REGISTRY, **extra}
                text = json.dumps(data)
                (root / "scenes.json").write_text(text)
                self.assertEqual(main(["video-scenes-migrate", str(root), "--write"]), 1)
                self.assertEqual((root / "scenes.json").read_text(), text)


if __name__ == "__main__":
    unittest.main()
