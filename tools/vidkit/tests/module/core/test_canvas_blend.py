import unittest

from PIL import Image

from vidkit.core import PillowCanvas, PillowFrameBlender


class TestCanvasPaste(unittest.TestCase):
    def test_canvas_paste_replaces_region_and_clips(self):
        """VK-05: a smaller opaque image replaces its region; what falls outside the canvas is cut."""
        c = PillowCanvas((6, 6), (0, 0, 0))
        c.paste(Image.new("RGB", (4, 4), (9, 8, 7)), (4, 4))
        self.assertEqual(c.image.getpixel((5, 5)), (9, 8, 7, 255))
        self.assertEqual(c.image.getpixel((3, 3)), (0, 0, 0, 255))
        c.paste(Image.new("RGB", (4, 4), (1, 1, 1)), (-2, -2))
        self.assertEqual((c.image.getpixel((0, 0)), c.image.getpixel((2, 2))), ((1, 1, 1, 255), (0, 0, 0, 255)))

    def test_canvas_paste_origin_is_integer(self):
        with self.assertRaises(ValueError):
            PillowCanvas((4, 4)).paste(Image.new("RGB", (2, 2)), (0.5, 0))


class TestFrameBlender(unittest.TestCase):
    def test_blender_contract_ends_and_size(self):
        """VK-11 / VK-47: u = 0 gives a, u = 1 gives b, the size is kept; unequal sizes are refused."""
        a, b = Image.new("RGBA", (3, 2), (10, 20, 30, 255)), Image.new("RGBA", (3, 2), (250, 240, 230, 255))
        bl = PillowFrameBlender()
        self.assertEqual(bl.blend(a, b, 0.0).tobytes(), a.tobytes())
        self.assertEqual(bl.blend(a, b, 1.0).tobytes(), b.tobytes())
        self.assertEqual(bl.blend(a, b, 0.5).size, (3, 2))
        with self.assertRaises(ValueError):
            bl.blend(a, Image.new("RGBA", (2, 2)), 0.5)
