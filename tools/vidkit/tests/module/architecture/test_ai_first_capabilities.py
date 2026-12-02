"""VK-113 & AI-first rule 3 (D-196): every registered capability is inspectable without eyes."""
import unittest

from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.models import scene_keys


class TestAiFirstCapabilities(unittest.TestCase):
    def test_ai_first_capabilities_are_registered_and_inspectable(self):
        """VK-113: every FX in the key catalogue is registered in `standard_layer_registry` so `video-frame --info` and `qa` lint can inspect its `Layer`."""
        registry = standard_layer_registry()
        for fx_code, _keys in scene_keys.FX_KEYS:
            factory = registry.get(fx_code)
            self.assertIsNotNone(factory, f"{fx_code} missing from standard_layer_registry")
            self.assertTrue(callable(factory) or hasattr(factory, "make"), f"{fx_code} factory cannot produce a Layer for --info/lint")
