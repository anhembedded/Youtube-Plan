"""Module tests for `video-scenes-migrate` (VK-153, D-205 section 3.3)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.intent import DefaultIntentExpander, expansion_to_dict, parse_intent_pack, parse_intent_scene, parse_video_registry
from vidkit.project import main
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

    def test_a_key_the_intent_layer_cannot_say_keeps_layers_and_names_it(self):
        old = _expand(SHOTS)
        old.pop("shots", None)
        old["cameras"]["SC-1_s1"]["ease"] = "smooth"
        new, why = ReverseSceneMigrator().migrate(old, PACK, REGISTRY)
        self.assertIsNone(new)
        self.assertIn("ease", why)

    def test_unknown_effect_and_parallax_are_listed_not_guessed(self):
        sc = {"name": "S", "layers": [{"fx": "FX-08", "span": [0, "end"]}]}
        self.assertIn("no intent form", ReverseSceneMigrator().migrate(sc, PACK, REGISTRY)[1])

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
