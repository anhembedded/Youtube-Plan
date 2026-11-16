"""Module tests for FX-23 MiniMap (VK-75, CR-1, CR-2)."""
import unittest

from PIL import Image, ImageDraw

from tests.fakes.doubles import FakeCamera, make_ctx
from vidkit.core import PillowCanvas, Picture
from vidkit.fx import MiniMap

LABELS = ("THÁI SƠN", "TẾ NAM")


def scroll() -> Picture:
    """A long low picture: blue left half, red right half, so the strip shows where it is."""
    image = Image.new("RGB", (2800, 140), (30, 40, 200))
    ImageDraw.Draw(image).rectangle((1400, 0, 2800, 140), fill=(200, 40, 30))
    return Picture(image, (0, 0, 0))


def gold_columns(canvas: PillowCanvas, accent) -> list[int]:
    """The columns of the frame that hold the marker's gold line (the accent colour, within a small tolerance)."""
    pixels, (w, h) = canvas.image.convert("RGB").load(), canvas.size
    return [x for x in range(w) if any(max(abs(pixels[x, y][i] - accent[i]) for i in range(3)) < 12 for y in range(h))]


class TestMiniMapModule(unittest.TestCase):
    def test_vk_75_cr1_draws_inside_both_frame_shapes_near_the_top(self):
        """VK-75, CR-1: on a vertical and a horizontal frame the strip and its labels lie inside the frame, in the upper part, centred."""
        ctx = make_ctx()
        for size in ((1080, 1920), (1920, 1080)):
            canvas = PillowCanvas(size, (120, 120, 120))
            before = canvas.image.tobytes()
            mini = MiniMap(FakeCamera(left=1000, width=400), scroll(), (0.0, 4.0), labels=LABELS)
            mini.draw(canvas, 2.0, ctx)
            rect = mini.bounds(2.0, ctx, size)
            self.assertNotEqual(before, canvas.image.tobytes())
            self.assertTrue(0 <= rect.x0 < rect.x1 <= size[0] and 0 <= rect.y0 < rect.y1 <= size[1], f"{rect} outside {size}")
            self.assertLess(rect.y1, size[1] * 0.25)
            self.assertAlmostEqual((rect.x0 + rect.x1) / 2, size[0] / 2, delta=size[0] * 0.03)

    def test_vk_75_the_gold_window_moves_with_the_camera_across_the_strip(self):
        """VK-75: a camera that pans left makes the gold window cross the strip from right to left, and the window stays on the strip."""
        ctx, accent = make_ctx(), make_ctx().theme.accent
        mini = MiniMap(FakeCamera(left=2000, speed=-400, width=400), scroll(), (0.0, 4.0), labels=LABELS)
        centres = []
        for t in (0.5, 1.5, 2.5):
            canvas = PillowCanvas((1080, 1920), (120, 120, 120))
            mini.draw(canvas, t, ctx)
            cols = gold_columns(canvas, accent)
            self.assertTrue(cols, "no gold window drawn")
            centres.append((cols[0] + cols[-1]) / 2)
        self.assertGreater(centres[0], centres[1])
        self.assertGreater(centres[1], centres[2])
        rect = mini.bounds(0.5, ctx, (1080, 1920))
        self.assertTrue(all(rect.x0 <= c <= rect.x1 for c in centres))

    def test_vk_75_the_window_is_about_as_wide_as_the_camera_crop_share(self):
        """VK-75: a crop of a quarter of the picture is a window of about a quarter of the strip's width."""
        ctx = make_ctx()
        mini = MiniMap(FakeCamera(left=700, width=700), scroll(), (0.0, 4.0))
        canvas = PillowCanvas((1080, 1920), (120, 120, 120))
        mini.draw(canvas, 2.0, ctx)
        cols = gold_columns(canvas, ctx.theme.accent)
        strip = mini.bounds(2.0, ctx, (1080, 1920))
        share = (cols[-1] - cols[0]) / (strip.x1 - strip.x0)
        self.assertAlmostEqual(share, 0.25, delta=0.06)

    def test_vk_75_nothing_is_drawn_or_reported_outside_the_span(self):
        """VK-75: outside the span the frame is untouched and there are no bounds (the lint sees no text)."""
        ctx = make_ctx()
        mini = MiniMap(FakeCamera(left=1000, width=400), scroll(), (1.0, 3.0), labels=LABELS)
        canvas = PillowCanvas((1080, 1920), (120, 120, 120))
        before = canvas.image.tobytes()
        mini.draw(canvas, 5.0, ctx)
        self.assertEqual(before, canvas.image.tobytes())
        self.assertIsNone(mini.bounds(5.0, ctx, (1080, 1920)))

    def test_vk_75_the_labels_add_a_line_below_the_strip(self):
        """VK-75: with labels the ink is taller than without, and the labels sit under the strip, not over the picture's top edge."""
        ctx = make_ctx()
        bare = MiniMap(FakeCamera(left=1000, width=400), scroll(), (0.0, 4.0)).bounds(2.0, ctx, (1080, 1920))
        named = MiniMap(FakeCamera(left=1000, width=400), scroll(), (0.0, 4.0), labels=LABELS).bounds(2.0, ctx, (1080, 1920))
        self.assertGreater(named.y1 - named.y0, bare.y1 - bare.y0)
        self.assertAlmostEqual(named.y0, bare.y0, delta=2)

    def test_vk_75_the_same_frame_twice_is_identical(self):
        """VK-75, VK-01: a frame depends only on `t` and the context: two draws at the same time are byte-equal."""
        ctx = make_ctx()
        mini = MiniMap(FakeCamera(left=1000, speed=-100, width=400), scroll(), (0.0, 4.0), labels=LABELS)
        images = []
        for _ in range(2):
            canvas = PillowCanvas((540, 960), (120, 120, 120))
            mini.draw(canvas, 1.3, ctx)
            images.append(canvas.image.tobytes())
        self.assertEqual(images[0], images[1])


if __name__ == "__main__":
    unittest.main()
