import unittest

from tests.fakes.doubles import SMALL, make_picture
from vidkit.niche import NicheProfile, SingleObjectRequest, SingleObjectUseCase


class TestNiche(unittest.TestCase):
    def test_single_object_use_case_layers_in_order_with_matching_source(self):
        """VK-37 (part): image, source line, caption, bottom to top; the image and the source line carry the same credit."""
        scene = SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "Short sword", "The Met", SMALL))
        self.assertEqual([layer.kind for layer in scene.layers], ["image", "source_line", "text"])
        self.assertEqual((scene.layers[0].source, scene.layers[1].text, scene.layers[2].text), ("The Met", "The Met", "Short sword"))
        from vidkit.core import Span
        self.assertEqual(scene.layers[0].span, Span(0.0, SMALL.seconds))

    def test_profile_becomes_a_theme(self):
        theme = NicheProfile("x", "BeVietnamPro", background=(1, 2, 3), title_y=500).to_theme()
        self.assertEqual((theme.background, theme.title_y), ((1, 2, 3), 500))
