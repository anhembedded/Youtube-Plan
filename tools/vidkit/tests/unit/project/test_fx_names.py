import unittest

from vidkit.project.impl.fx_names import canonical_fx
from vidkit.project.models.fx_names import FX_NAMES, NAME_CLASH


class TestFxNames(unittest.TestCase):
    def test_a_name_gives_its_code_and_everything_else_comes_back_unchanged(self):
        """VK-149: `micro-push` reads as `FX-01`; a code, a layer word like `group`, an unknown word and a non-string are left for the usual checks."""
        self.assertEqual(canonical_fx("micro-push"), "FX-01")
        for same in ("FX-01", "group", "no-such-effect", None, 3):
            self.assertEqual(canonical_fx(same), same)

    def test_names_are_unique_kebab_case_one_per_code_and_clash_with_no_layer_word(self):
        """VK-149: no two names or codes repeat, every name is kebab-case, and none is a word that already names something in `fx`."""
        names, codes = [n for n, _ in FX_NAMES], [c for _, c in FX_NAMES]
        self.assertEqual(len(set(names)), len(names))
        self.assertEqual(len(set(codes)), len(codes))
        self.assertTrue(all(n == n.lower() and " " not in n and "_" not in n for n in names))
        self.assertEqual(set(names) & set(NAME_CLASH), set())


class TestKeyUnits(unittest.TestCase):
    def test_a_key_with_a_unit_shows_it_in_describe_and_the_json(self):
        """VK-150: `KeySpec.unit` is written for pixel keys and reaches `video-describe` text and `--json`; a key without a unit says none."""
        from vidkit.project.impl.scene_schema import describe_text
        text, data = describe_text("FX-01")
        units = {k["name"]: k["unit"] for k in data["keys"]}
        self.assertIn("unit", next(iter(data["keys"])))
        text, data = describe_text("layer")
        by_name = {k["name"]: k["unit"] for k in data["keys"]}
        self.assertEqual(by_name["blur_max"], "px")
        self.assertEqual(by_name["parent_offset"], "px")
        self.assertIn("parent_offset (any, px)", text)
        self.assertEqual(units.get("picture", ""), "")
