import unittest

from vidkit.core import Theme, VidkitError


class TestTheme(unittest.TestCase):
    def test_theme_defaults_and_runnable_doctest(self):
        """VK-67, VK-40: Theme has all visual properties with defaults preserving backward compatibility, and doctest matches."""
        theme = Theme()
        self.assertEqual(theme.card_style, "panel")
        self.assertEqual(theme.corner_radius, 28)
        self.assertEqual(theme.panel_opacity, 0.84)
        self.assertTrue(theme.pulse)
        self.assertEqual(theme.caps_tracking, 0.12)
        self.assertEqual(theme.paper, (243, 240, 233))
        self.assertEqual(theme.ink, (31, 31, 33))
        self.assertEqual(theme.accent_deep, (150, 122, 52))
        self.assertEqual(theme.patina, (104, 114, 98))
        self.assertEqual(theme.rule, (120, 120, 118))
        self.assertEqual(theme.rule_weight, 1)
        self.assertEqual(theme.subtitle_text, (255, 255, 255))
        self.assertEqual(theme.subtitle_stroke, (20, 20, 20))
        self.assertEqual(theme.source_testimony, (36, 59, 85))
        self.assertEqual(theme.source_record, (140, 74, 47))
        self.assertEqual(theme.source_photo, (70, 68, 62))
        self.assertEqual(theme.source_today, (84, 102, 86))

    def test_theme_custom_properties(self):
        """VK-67: Theme accepts custom visual identity properties for niches."""
        theme = Theme(
            card_style="label",
            corner_radius=0,
            panel_opacity=1.0,
            pulse=False,
            paper=(240, 235, 225),
            ink=(25, 25, 25),
            rule_weight=2,
            subtitle_text=(240, 240, 240),
            subtitle_stroke=(10, 10, 10),
        )
        self.assertEqual(theme.card_style, "label")
        self.assertEqual(theme.corner_radius, 0)
        self.assertEqual(theme.panel_opacity, 1.0)
        self.assertFalse(theme.pulse)
        self.assertEqual(theme.rule_weight, 2)
        self.assertEqual(theme.subtitle_text, (240, 240, 240))

    def test_theme_rejects_invalid_values_with_fix(self):
        """VK-67, VK-42: invalid card_style, negative corner_radius, out-of-range opacity or zero rule_weight are rejected with fix."""
        with self.assertRaises(VidkitError) as cm:
            Theme(card_style="unknown")
        self.assertIn("fix:", str(cm.exception))

        with self.assertRaises(VidkitError) as cm:
            Theme(corner_radius=-1)
        self.assertIn("fix:", str(cm.exception))

        with self.assertRaises(VidkitError) as cm:
            Theme(panel_opacity=1.5)
        self.assertIn("fix:", str(cm.exception))

        with self.assertRaises(VidkitError) as cm:
            Theme(rule_weight=0)
        self.assertIn("fix:", str(cm.exception))
