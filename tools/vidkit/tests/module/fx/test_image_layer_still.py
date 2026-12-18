"""Module tests for the warped picture a still `ImageLayer` overlay keeps (VK-01, VK-145, EPIC-052A PF-3)."""
from __future__ import annotations

import unittest

from PIL import Image

from vidkit.core import Ctx, Picture, PillowCanvas, Theme
from vidkit.fx.impl.image_layer import ImageLayer
from vidkit.fx.impl.micro_push import MicroPush
from vidkit.scene import ReflectiveFingerprinter

from vidkit.core import Affine


class CountingWarper:
    """A warper that counts its calls and warps like the transform itself."""

    def __init__(self) -> None:
        self.calls = 0

    def warp(self, transform: Affine, image: Image.Image, size: tuple[int, int]) -> Image.Image:
        self.calls += 1
        return transform.warp(image, size)


def picture() -> Picture:
    image = Image.new("RGBA", (40, 20), (0, 0, 0, 0))
    image.paste((200, 30, 30, 255), (5, 4, 30, 16))
    return Picture(image, (9, 8, 7))


class TestStillOverlay(unittest.TestCase):
    def draw(self, layer, warper, size=(64, 64), t=0.0):
        canvas = PillowCanvas(size)
        canvas.fill((1, 2, 3))
        layer.draw(canvas, t, Ctx(Theme(), None, None, None, warper=warper))
        return canvas.image.tobytes()

    def test_vk01_a_still_overlay_is_warped_once_and_every_frame_is_the_same(self):
        """VK-01: the warper is called on the first frame only, and the frames are byte for byte as the uncached ones."""
        layer, warper = ImageLayer(picture(), (0.0, 5.0), "x", motion=_Still(), transparent=True), CountingWarper()
        frames = [self.draw(layer, warper, t=t) for t in (0.0, 1.0, 2.0)]
        fresh = self.draw(ImageLayer(picture(), (0.0, 5.0), "x", motion=_Still(), transparent=True), CountingWarper())
        self.assertEqual((warper.calls, frames[0] == frames[1] == frames[2], frames[0] == fresh), (1, True, True))

    def test_vk01_a_moving_overlay_is_warped_every_frame(self):
        """VK-01: with a moving motion nothing is kept."""
        layer, warper = ImageLayer(picture(), (0.0, 5.0), "x", motion=MicroPush(), transparent=True), CountingWarper()
        for t in (0.0, 1.0, 2.0):
            self.draw(layer, warper, t=t)
        self.assertEqual(warper.calls, 3)

    def test_vk01_another_frame_size_or_warper_is_not_served_from_the_kept_picture(self):
        """VK-01: the key is the frame size and scale, the dependency is the warper: a change draws again."""
        layer, first = ImageLayer(picture(), (0.0, 5.0), "x", motion=_Still(), transparent=True), CountingWarper()
        self.draw(layer, first)
        self.draw(layer, first, size=(80, 48))
        self.assertEqual(first.calls, 2)
        second = CountingWarper()
        self.draw(layer, second, size=(80, 48))
        self.assertEqual(second.calls, 1)

    def test_vk145_the_scene_cache_key_is_the_same_before_and_after_the_layer_is_drawn(self):
        """VK-145: the kept picture is not part of what the layer is made of."""
        layer, fingerprinter = ImageLayer(picture(), (0.0, 5.0), "x", motion=_Still(), transparent=True), ReflectiveFingerprinter("SC-1")
        before = fingerprinter.fingerprint(layer)
        self.draw(layer, CountingWarper())
        self.assertEqual(fingerprinter.fingerprint(layer), before)
        self.assertNotEqual(fingerprinter.fingerprint(ImageLayer(picture(), (0.0, 5.0), "other", motion=_Still(), transparent=True)), before)

    def test_vk145_clear_cache_forgets_the_kept_picture(self):
        """VK-145: `clear_cache` empties it, so the next frame warps again."""
        layer, warper = ImageLayer(picture(), (0.0, 5.0), "x", motion=_Still(), transparent=True), CountingWarper()
        self.draw(layer, warper)
        layer.clear_cache()
        self.draw(layer, warper)
        self.assertEqual(warper.calls, 2)


class _Still(MicroPush):
    """A motion that does not move: scale 1 at every second."""

    @property
    def moving(self) -> bool:
        return False

    def scale_at(self, t: float) -> float:
        return 1.0


if __name__ == "__main__":
    unittest.main()
