"""VK-144 (D-200): numbers a layer leaves out come from `pack.defaults`; what the layer writes wins."""
import unittest

from vidkit.project.impl.intent_wiring import resolve_pack_defaults

DEFAULTS = {"effect": {"strength": 0.6}, "effect_params": {"vignette": {"amount": 0.5, "dither": 1.5}}, "react": {"amount": 0.2, "property": "opacity"}, "depth": {"blur_max": 20, "focus_depth": 1}}


class TestVk144PackDefaults(unittest.TestCase):
    def test_vk144_effect_gets_strength_and_named_effect_numbers(self):
        """VK-144: an `effect` layer gets the pack's strength, and a named effect gets its numbers; the layer's own `amount` wins."""
        scenes = [{"layers": [{"fx": "effect", "effects": ["vignette", {"name": "vignette", "amount": 0.9}]}]}]
        resolve_pack_defaults(scenes, DEFAULTS)
        layer = scenes[0]["layers"][0]
        self.assertEqual(layer["strength"], 0.6)
        self.assertEqual(layer["effects"][0], {"amount": 0.5, "dither": 1.5, "name": "vignette"})
        self.assertEqual(layer["effects"][1], {"amount": 0.9, "dither": 1.5, "name": "vignette"})

    def test_vk144_react_and_depth_fill_the_missing_keys_only(self):
        """VK-144: `react` and `depth` layers take the pack's numbers for keys they do not write."""
        scenes = [{"layers": [{"fx": "FX-01", "react": {"to": "voice", "amount": 0.4}, "depth": 2}]}]
        resolve_pack_defaults(scenes, DEFAULTS)
        layer = scenes[0]["layers"][0]
        self.assertEqual(layer["react"], {"to": "voice", "amount": 0.4, "property": "opacity"})
        self.assertEqual((layer["blur_max"], layer["focus_depth"]), (20, 1))

    def test_vk144_layers_inside_a_group_are_filled_too(self):
        """VK-144: the layers of a group get the same defaults."""
        scenes = [{"layers": [{"fx": "group", "layers": [{"fx": "effect", "effects": []}]}]}]
        resolve_pack_defaults(scenes, DEFAULTS)
        self.assertEqual(scenes[0]["layers"][0]["layers"][0]["strength"], 0.6)

    def test_vk144_no_defaults_changes_nothing(self):
        """VK-144: an empty or wrong-typed `pack.defaults` leaves the scenes as they were."""
        scenes = [{"layers": [{"fx": "effect", "effects": ["glow"]}]}]
        resolve_pack_defaults(scenes, "nonsense")
        self.assertEqual(scenes, [{"layers": [{"fx": "effect", "effects": ["glow"]}]}])


if __name__ == "__main__":
    unittest.main()
