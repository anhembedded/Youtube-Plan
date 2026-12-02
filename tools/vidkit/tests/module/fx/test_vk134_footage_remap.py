"""Module tests: a footage layer shows the frame its time map points at (VK-134)."""
import unittest

from tests.fakes.doubles import flat_footage, make_ctx
from vidkit.core import PaddedLanczosSampler, PillowCanvas
from vidkit.fx import FootageLayer, FreezeRemap, PointRemap, ReverseRemap, TimeMapPoint

RED, GREEN, BLUE = (255, 0, 0), (0, 255, 0), (0, 0, 255)


def _clip():
    return flat_footage([RED] * 10 + [GREEN] * 10 + [BLUE] * 10, fps=10.0)


def _shown(layer, t) -> int:
    canvas = PillowCanvas((72, 48), (0, 0, 0))
    layer.draw(canvas, t, make_ctx())
    px = canvas.image.convert("RGB").getpixel((36, 24))
    return max(range(3), key=lambda k: px[k])


class TestVk134FootageRemap(unittest.TestCase):
    def _layer(self, remap):
        return FootageLayer(_clip(), PaddedLanczosSampler(), "SRC", (0.0, 3.0), remap=remap)

    def test_vk134_without_a_remap_the_layer_plays_as_before(self):
        """VK-134: no remap keeps the old frame rule (red, green, blue over three seconds)."""
        self.assertEqual([_shown(self._layer(None), t) for t in (0.5, 1.5, 2.5)], [0, 1, 2])
        self.assertIsNone(self._layer(None).detail_at(1.0))

    def test_vk134_freeze_reverse_and_points_pick_the_expected_colour(self):
        """VK-134: freeze at 0.5 stays red; reverse starts on blue; a map that jumps ahead shows green early."""
        self.assertEqual([_shown(self._layer(FreezeRemap(0.5)), t) for t in (0.2, 1.5, 2.5)], [0, 0, 0])
        self.assertEqual([_shown(self._layer(ReverseRemap(3.0)), t) for t in (0.2, 1.5, 2.8)], [2, 1, 0])
        fast = PointRemap([TimeMapPoint(0.0, 0.0), TimeMapPoint(1.0, 1.5), TimeMapPoint(3.0, 2.9)])
        self.assertEqual(_shown(self._layer(fast), 0.9), 1)

    def test_vk134_info_text_names_the_map_the_clip_second_and_the_frame(self):
        """VK-134: `detail_at` states the map and what it shows now."""
        text = self._layer(ReverseRemap(3.0)).detail_at(1.0)
        self.assertIn("reverse", text)
        self.assertIn("clip 2.00s frame 20", text)


if __name__ == "__main__":
    unittest.main()
