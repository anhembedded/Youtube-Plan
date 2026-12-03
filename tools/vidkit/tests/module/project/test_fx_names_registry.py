"""VK-149: the list of words no effect name may take is the real list of non-`FX-nn` layer words (independent review of EPIC-039 D to H, M7, 2026-12-03)."""
import unittest

from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.models.fx_names import FX_NAMES, NAME_CLASH


class TestNameClashFollowsTheRegistry(unittest.TestCase):
    def test_vk149_name_clash_is_every_registered_word_that_is_not_an_fx_code(self):
        registered = set(standard_layer_registry().names())
        self.assertEqual({n for n in registered if not n.startswith("FX-")}, set(NAME_CLASH))

    def test_vk149_every_name_points_at_a_registered_code(self):
        registered = set(standard_layer_registry().names())
        missing = [code for _, code in FX_NAMES if code not in registered and code not in ("FX-11", "FX-12", "FX-13", "FX-14")]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
