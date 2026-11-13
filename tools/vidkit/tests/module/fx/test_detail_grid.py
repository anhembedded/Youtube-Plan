import unittest

from PIL import Image, ImageChops

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import PaddedLanczosSampler, PillowCanvas, VidkitError
from vidkit.fx import DetailGrid, GridCell

SIZE, SPAN = (270, 480), (0.0, 6.0)
PIC = make_picture()
OTHER = make_picture(rect=(250, 60, 380, 200), colour=(200, 40, 40))
CELLS = [GridCell((100, 120, 300, 180), "ROBE", 1.0), GridCell((250, 60, 380, 200), "HEAD", 2.0), GridCell((240, 50, 390, 210), "EAR", 3.0), GridCell((0, 0, 400, 300), "WHOLE", 4.0, 1.05)]


def grid(**kw):
    return DetailGrid(PIC, (100, 120, 300, 180), OTHER, kw.pop("cells", CELLS), PaddedLanczosSampler(), "A | B", SPAN, **kw)


def drawn(layer, t):
    canvas = PillowCanvas(SIZE, (0, 0, 0))
    layer.draw(canvas, t, make_ctx())
    return canvas.image.convert("RGB")


def cell_pixels(layer, image, i):
    x0, y0, x1, y1 = layer.rect(i, SIZE)
    return image.crop((x0 + 4, y0 + 4, x1 - 4, y1 - 4 - 22))


def empty(img):
    return img.getcolors(img.width * img.height) is not None and len(img.getcolors(img.width * img.height)) == 1


class TestDetailGrid(unittest.TestCase):
    def test_cells_fill_in_one_after_another_and_stay(self):
        """VK-60 (video 06, SC-2: the details of the lower picture were to appear as the voice named them, four to a screen): at each cell's second its box appears
        in its own place of the grid, a cell that has appeared stays to the end, and a cell whose second has not come is still empty."""
        layer = grid()
        before, after = drawn(layer, 0.5), drawn(layer, 3.4)
        self.assertTrue(empty(cell_pixels(layer, before, 0)))
        self.assertFalse(empty(cell_pixels(layer, after, 0)))
        self.assertFalse(empty(cell_pixels(layer, after, 1)))
        self.assertFalse(empty(cell_pixels(layer, after, 2)))
        self.assertTrue(empty(cell_pixels(layer, after, 3)))
        self.assertFalse(empty(cell_pixels(layer, drawn(layer, 5.9), 3)))

    def test_cells_are_laid_out_in_reading_order_below_the_picture(self):
        """VK-60: four cells in two columns under a half-frame picture are 135 x 120 pixels each, left to right and then down, side by side without gaps."""
        layer = grid()
        self.assertEqual([layer.rect(i, SIZE) for i in range(4)], [(0, 240, 135, 360), (135, 240, 270, 360), (0, 360, 135, 480), (135, 360, 270, 480)])
        wide = grid(columns=1, cells=CELLS[:2], split=0.4)
        self.assertEqual([wide.rect(i, SIZE) for i in range(2)], [(0, 192, 270, 336), (0, 336, 270, 480)])

    def test_a_cell_fades_in_over_the_slide_time_and_the_picture_above_always_shows(self):
        """VK-60: a cell is half there midway through its `slide` seconds and fully there after; the top picture is drawn before any cell appears; the effect is on only
        inside its span."""
        layer = grid(slide=0.4)
        self.assertEqual((layer.appear(0, 0.9), layer.appear(0, 1.4)), (0.0, 1.0))
        self.assertAlmostEqual(layer.appear(0, 1.2), 0.5)
        top = drawn(layer, 0.1).crop((0, 0, SIZE[0], 230))
        self.assertGreater(len(top.getcolors(SIZE[0] * 230)), 1)
        self.assertEqual((layer.amount(-0.1), layer.amount(3.0), layer.amount(6.0)), (0.0, 1.0, 0.0))

    def test_a_grid_that_follows_a_split_continues_its_push_with_since(self):
        """VK-60 (video 06, SC-2: the grid takes over from FX-06 after eight seconds and the top picture jumped back to its first size): with `since` the top picture is
        drawn as if the push had started then, so a grid that starts at 2 s with `since=0` shows the same top as one that started at 0 s."""
        top = lambda layer, t: drawn(layer, t).crop((0, 0, SIZE[0], 230))
        early, late = grid(), DetailGrid(PIC, (100, 120, 300, 180), OTHER, CELLS, PaddedLanczosSampler(), "A | B", (2.0, 6.0), since=0.0)
        restarted = DetailGrid(PIC, (100, 120, 300, 180), OTHER, CELLS, PaddedLanczosSampler(), "A | B", (2.0, 6.0))
        self.assertEqual(top(early, 3.5).tobytes(), top(late, 3.5).tobytes())
        self.assertNotEqual(top(early, 3.5).tobytes(), top(restarted, 3.5).tobytes())

    def test_a_cell_second_is_a_scene_second_whatever_the_span_starts_at(self):
        """VK-60 (video 06, SC-2: the grid starts eight seconds in and its cells appeared eight seconds late): a cell with `at` 9 s is empty at 8.9 s and there at 9.4 s of
        a grid whose span starts at 8 s."""
        late = DetailGrid(PIC, (100, 120, 300, 180), OTHER, [GridCell((100, 120, 300, 180), "A", 9.0)], PaddedLanczosSampler(), "A | B", (8.0, 14.0))
        self.assertEqual((late.appear(0, 8.9), late.appear(0, 9.4)), (0.0, 1.0))
        self.assertTrue(empty(cell_pixels(late, drawn(late, 8.5), 0)))
        self.assertFalse(empty(cell_pixels(late, drawn(late, 9.4), 0)))

    def test_the_label_is_drawn_in_a_band_at_the_bottom_of_its_cell(self):
        """VK-60: a cell with a label differs from the same cell with an empty label only in its bottom band, so the label stays clear of the subtitles over the middle of
        the frame."""
        with_label, without = grid(cells=[GridCell((100, 120, 300, 180), "ROBE", 0.0)]), grid(cells=[GridCell((100, 120, 300, 180), "", 0.0)])
        diff = ImageChops.difference(drawn(with_label, 1.0), drawn(without, 1.0)).getbbox()
        x0, y0, x1, y1 = with_label.rect(0, SIZE)
        self.assertTrue(diff and diff[1] >= y1 - 30 and diff[3] <= y1)

    def test_a_grid_without_cells_or_with_a_bad_split_or_cell_is_refused(self):
        """VK-60: no cell, no column, a split outside 0.1 to 0.9, a slide of 0, a box without size or a cell before the start is a VidkitError that says what to write."""
        for bad in (dict(cells=[]), dict(columns=0), dict(split=0.95), dict(slide=0.0)):
            with self.subTest(bad), self.assertRaises(VidkitError):
                grid(**bad)
        for make in (lambda: GridCell((5, 5, 5, 9), "A", 1.0), lambda: GridCell((0, 0, 5, 5), "A", -1.0), lambda: GridCell((0, 0, 5, 5), "A", 1.0, 0.0)):
            with self.subTest(make), self.assertRaises(VidkitError):
                make()


if __name__ == "__main__":
    unittest.main()
