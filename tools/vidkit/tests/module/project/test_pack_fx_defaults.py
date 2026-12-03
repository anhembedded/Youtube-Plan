import unittest

from vidkit.project.impl.intent_wiring import resolve_pack_defaults


class TestPackFxDefaults(unittest.TestCase):
    def test_vk154_a_default_by_effect_name_or_code_fills_what_a_layer_leaves_out_and_never_beats_the_layer(self):
        """VK-154: `defaults.fx["micro-push"]` fills a layer written with the name or the code, also inside a group; a key the layer writes wins; other effects are untouched."""
        scenes = [{"layers": [{"fx": "micro-push"}, {"fx": "FX-01"}, {"fx": "FX-01", "dz": 0.05}, {"fx": "FX-02"},
                              {"fx": "group", "layers": [{"fx": "FX-01"}]}]}]
        resolve_pack_defaults(scenes, {"fx": {"micro-push": {"dz": 0.2}, "FX-02": {"backdrop": [1, 2, 3]}}})
        layers = scenes[0]["layers"]
        self.assertEqual([layers[0].get("dz"), layers[1].get("dz"), layers[2].get("dz"), layers[3].get("dz")], [0.2, 0.2, 0.05, None])
        self.assertEqual(layers[3]["backdrop"], [1, 2, 3])
        self.assertEqual(layers[4]["layers"][0]["dz"], 0.2)
        self.assertNotIn("backdrop", layers[0])

    def test_vk154_a_pack_without_fx_defaults_changes_nothing(self):
        """VK-154: an absent or malformed `fx` table leaves every layer as written."""
        for table in ({}, {"fx": []}, {"fx": {"FX-01": 3}}):
            scenes = [{"layers": [{"fx": "FX-01"}]}]
            resolve_pack_defaults(scenes, table)
            self.assertEqual(scenes, [{"layers": [{"fx": "FX-01"}]}])

    def test_vk154_alias_and_code_defaults_merge_and_invalid_layer_values_do_not_crash(self):
        """VK-154, N7: an alias and its code contribute distinct defaults; an unhashable invalid `fx` reaches later validation."""
        scenes = [{"layers": [{"fx": "FX-01"}, {"fx": ["invalid"]}]}]
        resolve_pack_defaults(scenes, {"fx": {"micro-push": {"dz": 0.2}, "FX-01": {"max_zoom": 2}}})
        self.assertEqual(scenes[0]["layers"][0], {"fx": "FX-01", "dz": 0.2, "max_zoom": 2})
        self.assertEqual(scenes[0]["layers"][1], {"fx": ["invalid"]})
