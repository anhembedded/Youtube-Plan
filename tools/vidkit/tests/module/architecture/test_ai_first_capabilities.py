"""VK-113 & AI-first rule 3 (D-196): every registered capability is inspectable without eyes."""
import unittest

from vidkit.audio import AudioDucker
from vidkit.comic import CharacterBundleSource, LayerDecomposer, PanelFrameLayout
from vidkit.core import Blender
from vidkit.fx import ParallaxPolicy, ShapeAnchor, TextAnimator
from vidkit.intent import FormatReframer, FramingPolicy, IntentExpander, TemplateExpander
from vidkit.project.contracts.remotion_prop_checker import RemotionPropChecker
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.models import scene_keys
from vidkit.qa import LookDriftRule, MaskSubjectRule, MotionAnalyzer, SplitAttentionRule
from vidkit.render import ColourGrader, FootageFilter, MotionBlurPolicy
from vidkit.scene import LayerMotion


class TestAiFirstCapabilities(unittest.TestCase):
    def test_ai_first_capabilities_are_registered_and_inspectable(self):
        """VK-113: every FX in the key catalogue and every AI-first capability has a contract and machine inspection."""
        registry = standard_layer_registry()
        for fx_code, _keys in scene_keys.FX_KEYS:
            factory = registry.get(fx_code)
            self.assertIsNotNone(factory, f"{fx_code} missing from standard_layer_registry")
            self.assertTrue(callable(factory) or hasattr(factory, "make"), f"{fx_code} factory cannot produce a Layer for --info/lint")
        for contract in (
            IntentExpander, FramingPolicy, LayerMotion, Blender, ColourGrader,
            MotionBlurPolicy, TextAnimator, ShapeAnchor, ParallaxPolicy,
            AudioDucker, FootageFilter, TemplateExpander, FormatReframer,
            MotionAnalyzer, RemotionPropChecker,
            PanelFrameLayout, LayerDecomposer, CharacterBundleSource,
        ):
            self.assertTrue(hasattr(contract, "__abstractmethods__") and len(contract.__abstractmethods__) > 0)
        self.assertEqual(MaskSubjectRule().code, "LINT-MASK-EMPTY")
        self.assertEqual(LookDriftRule().code, "LINT-LOOK-DRIFT")
        self.assertEqual(SplitAttentionRule().code, "LINT-COMIC-SPLIT-ATTENTION")
