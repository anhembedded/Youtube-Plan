"""VK-177: the niche pack's `looks`, `easings` and `defaults` reach the layers of a timeline, as `scenes.json` once gave them (review of 2026-12-14)."""
import unittest

from vidkit.core import VidkitError
from vidkit.project.impl.scene_file_reader import SceneFileReader

WARM = {"tint": [255, 170, 80], "tint_amount": 0.2}


def data(*layers: dict) -> dict:
    return {"pictures": {"VA-01": "a.png"}, "scenes": [{"name": "A", "source": "The Met", "layers": list(layers)}]}


class TestPackTablesOnTheTimelinePath(unittest.TestCase):
    def test_vk177_a_named_look_becomes_the_numbers_of_the_pack_look(self):
        """VK-177 (VK-129): `look: warm` of an `adjust` layer is replaced by `pack.looks.warm`, and a number written on the layer still wins."""
        spec = SceneFileReader(looks={"warm": WARM}).read_data(data({"fx": "adjust", "look": "warm", "tint_amount": 0.5}), "t.json")
        extra = spec.scenes[0].layers[0].extra
        self.assertEqual((extra.get("tint"), extra.get("tint_amount"), "look" in extra), ([255, 170, 80], 0.5, False))

    def test_vk177_an_unknown_look_is_refused_with_the_near_name_or_the_pack_file(self):
        """VK-177: a typo names the nearest look; a name nothing like a known look says where to define it, the niche `pack.json`, not `scenes.json` (no such file any more)."""
        reader = SceneFileReader(looks={"warm": WARM})
        with self.assertRaises(VidkitError) as caught:
            reader.read_data(data({"fx": "adjust", "look": "wram"}), "t.json")
        self.assertIn("use `warm`", str(caught.exception))
        with self.assertRaises(VidkitError) as caught:
            reader.read_data(data({"fx": "adjust", "look": "sepia"}), "t.json")
        self.assertIn("known: warm", str(caught.exception))
        self.assertIn("niche `pack.json`", str(caught.exception))
        self.assertNotIn("scenes.json", str(caught.exception))

    def test_vk177_a_pack_ease_name_becomes_its_curve(self):
        """VK-177 (VK-130): `ease: snap` on a key is replaced by `pack.easings.snap`; a built-in name is left for the resolver."""
        keys = [{"t": 0.0, "x": 0.0, "ease": "snap"}, {"t": 1.0, "x": 10.0, "ease": "linear"}]
        spec = SceneFileReader(easings={"snap": "bezier(0.2,0,0,1)"}).read_data(data({"fx": "FX-01", "picture": "VA-01", "keys": keys}), "t.json")
        self.assertEqual([k["ease"] for k in spec.scenes[0].layers[0].extra["keys"]], ["bezier(0.2,0,0,1)", "linear"])

    def test_vk177_pack_defaults_fill_what_a_layer_leaves_out(self):
        """VK-177 (VK-144, VK-154): `defaults.fx.<name>.<key>` fills a key the layer leaves out and the key the layer writes wins."""
        defaults = {"fx": {"micro-push": {"dz": 0.05}}}
        spec = SceneFileReader(defaults=defaults).read_data(data({"fx": "micro-push", "picture": "VA-01"}, {"fx": "micro-push", "picture": "VA-01", "dz": 0.01}), "t.json")
        self.assertEqual([layer.dz for layer in spec.scenes[0].layers], [0.05, 0.01])

    def test_vk177_without_tables_nothing_changes(self):
        """VK-177: a reader built with no tables (or empty ones) reads a layer as before, and a look is refused as before."""
        spec = SceneFileReader(looks={}, easings={}, defaults={}).read_data(data({"fx": "micro-push", "picture": "VA-01"}), "t.json")
        self.assertEqual(spec.scenes[0].layers[0].dz, 0.03)
        with self.assertRaises(VidkitError):
            SceneFileReader().read_data(data({"fx": "adjust", "look": "warm"}), "t.json")


if __name__ == "__main__":
    unittest.main()
