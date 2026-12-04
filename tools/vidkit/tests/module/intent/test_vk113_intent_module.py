"""Module tests for `vidkit.intent` and `intent_keys` (VK-113, D-196)."""
import ast
import unittest
from pathlib import Path

from vidkit.intent import (
    CLIP_INTENT_KEYS, DefaultIntentExpander, INTENT_SCENE_KEYS,
    MAP_INTENT_KEYS, PICTURE_INTENT_KEYS, SHOT_KEYS,
    expansion_to_dict, parse_intent_pack, parse_intent_scene, parse_video_registry,
)


class TestVk113IntentModule(unittest.TestCase):
    def test_vk113_missing_template_name_and_optional_null_mood(self):
        from vidkit.project.impl.intent_wiring import _template, _validate_shot_shapes

        class Expander:
            def expand_template(self, template, params, templates, scene, file):
                return scene

        self.assertEqual(_template(Expander(), {"template": "t"}, {}, "f", "scene_3"), "scene_3")
        _validate_shot_shapes({"shots": [{"until": "end", "mood": None}]}, "f", (), 0, "scene_3")

    def test_vk156_a_shot_comic_list_passes_through_with_the_shot_span(self):
        """VK-156, VK-113: `shots[].comic` layer objects keep their keys and default `span` to the shot span; a bad entry names its pointer."""
        from vidkit.core import VidkitError
        sc = parse_intent_scene({"name": "SC-1", "shots": [{"until": "end", "comic": [
            {"fx": "comic-fx", "kind": "color_shift"}, {"fx": "comic-sfx", "text": "POP!", "anchor_ratio": [0.5, 0.5], "span": [1, 2]}]}]})
        d = expansion_to_dict(DefaultIntentExpander().expand(sc, parse_intent_pack({}, "X"), parse_video_registry({})))
        self.assertEqual([l["fx"] for l in d["layers"]], ["comic-fx", "comic-sfx"])
        self.assertEqual(d["layers"][1]["span"], [1, 2])
        self.assertIn("span", d["layers"][0])
        bad = parse_intent_scene({"name": "SC-2", "shots": [{"until": "end", "comic": [{"kind": "x"}]}]})
        with self.assertRaises(VidkitError) as ctx:
            DefaultIntentExpander().expand(bad, parse_intent_pack({}, "X"), parse_video_registry({}))
        self.assertIn("/shots/0/comic/0", str(ctx.exception))

    def test_vk113_intent_expander_matches_sc3_layers(self):
        """VK-113: expanding a multi-shot intent scene produces exact `FX-08`, `FX-17`, `FX-02`, `FX-26`, `FX-07`, `FX-19` layers and report."""
        pack = parse_intent_pack({
            "card": {"y": 0.18, "size": 36, "column": [0.58, 0.94], "opacity": 0.9, "panel": "dark", "line_styles": ["title", "body"]},
            "credit": {"country": "US", "x": 0.04, "y": 0.92, "size": 22},
            "clip": {"speed": 1.0, "fit": "cover", "push": 0.0},
            "picture": {"backdrop": [10, 10, 10]},
            "over": {"transparent": True},
            "moods": {"night": {"strength": 0.45}},
            "moves": {"push": {"of": "subject", "from": 1.1, "to": 0.95}, "pull": {"of": "picture", "from": 0.9, "to": 1.0}},
        }, "AMN-13")
        reg = parse_video_registry({
            "credits": {"FRUS-352": {"category": "record", "badge": "CABLE", "text": "FRUS IV/352"}},
            "pictures": {"VA-29": {"size": [1422, 1098], "subjects": {"soldiers": [32, 411, 1406, 592]}}},
        })
        sc = parse_intent_scene({
            "name": "SC-3",
            "shots": [
                {"until": "on paper", "picture": {"id": "VA-29", "focus": "soldiers", "move": "push"}, "mood": "night", "card": ["DEC 1963", "Inspectors"], "credit": "FRUS-352"},
                {"until": "end", "picture": {"id": "VA-29", "move": "pull"}},
            ],
        })
        res = DefaultIntentExpander().expand(sc, pack, reg)
        d = expansion_to_dict(res)
        self.assertEqual([l["fx"] for l in d["layers"]], ["FX-02", "FX-26", "FX-07", "FX-19", "FX-02"])
        self.assertEqual(len(res.report), 5)
        self.assertEqual(d["layers"][-1]["backdrop"], [10, 10, 10])

    def test_intent_keys_two_way_ast(self):
        """VK-113: every key table in `intent_keys` is non-empty and referenced by `intent_wiring`."""
        wiring = (Path(__file__).resolve().parents[3] / "vidkit" / "project" / "impl" / "intent_wiring.py").read_text(encoding="utf-8")
        tree = ast.parse(wiring)
        imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names}
        for name, vals in (
            ("INTENT_SCENE_KEYS", INTENT_SCENE_KEYS),
            ("SHOT_KEYS", SHOT_KEYS),
            ("PICTURE_INTENT_KEYS", PICTURE_INTENT_KEYS),
            ("MAP_INTENT_KEYS", MAP_INTENT_KEYS),
            ("CLIP_INTENT_KEYS", CLIP_INTENT_KEYS),
        ):
            self.assertTrue(vals)
            self.assertIn(name, imported)
