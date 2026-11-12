import unittest

from PIL import ImageFont

from vidkit.core import PillowCanvas, PillowTextRenderer, Rect, TextShadow, TextStyle

FONT = ImageFont.load_default(30)
R = PillowTextRenderer()
WHITE = TextStyle((255, 255, 255), 255, (20, 20, 20), 2)


class TestTextRender(unittest.TestCase):
    def test_core_text_alpha_leaves_no_hole(self):
        """VK-05: translucent text composited on an opaque canvas keeps alpha 255 everywhere and leaves other pixels alone."""
        bg = (40, 50, 60)
        canvas = PillowCanvas((120, 60), bg)
        layer = R.render((120, 60), "Hole", FONT, (60, 30), TextStyle((255, 255, 255), 100))
        canvas.composite(layer)
        self.assertTrue(all(canvas.image.getpixel((x, y))[3] == 255 for x in range(120) for y in range(60)))
        box = layer.getbbox()
        outside = [canvas.image.getpixel((x, y)) for x in range(120) for y in range(60) if not (box[0] <= x < box[2] and box[1] <= y < box[3])]
        self.assertTrue(all(p == bg + (255,) for p in outside))

    def test_canvas_rejects_layer_of_other_size(self):
        with self.assertRaises(ValueError):
            PillowCanvas((10, 10)).composite(R.render((5, 5), "a", FONT, (2, 2), WHITE))

    def test_text_is_centred_on_the_point(self):
        """VK-05: the ink of a single line is centred on `centre` within a pixel or two, horizontally and vertically."""
        b = R.ink_bounds(R.render((300, 120), "HEH", FONT, (150, 60), TextStyle((255, 255, 255))))
        self.assertAlmostEqual((b.x0 + b.x1) / 2, 150, delta=2)
        self.assertAlmostEqual((b.y0 + b.y1) / 2, 60, delta=6)

    def test_shadow_is_drawn_behind_the_text_and_offset(self):
        """VK-05: a shadow adds alpha around and below the glyphs, and the glyph pixels themselves keep the fill colour."""
        plain = R.render((300, 120), "I", FONT, (150, 60), TextStyle((255, 255, 255)))
        shaded = R.render((300, 120), "I", FONT, (150, 60), TextStyle((255, 255, 255), shadow=TextShadow((0, 0, 0), 230, 3, 6, 4, 5)))
        bp, bs = R.ink_bounds(plain), R.ink_bounds(shaded)
        self.assertGreater(bs.width, bp.width)
        self.assertGreater(bs.y1, bp.y1)
        cx, cy = int((bp.x0 + bp.x1) / 2), int((bp.y0 + bp.y1) / 2)
        self.assertEqual(shaded.getpixel((cx, cy)), (255, 255, 255, 255))

    def test_render_lines_shares_one_shadow_and_stacks_lines(self):
        """The lines of one block share a layer; the second line sits one line-height below the first."""
        style = TextStyle((255, 255, 255))
        one = R.ink_bounds(R.render((300, 200), "HE", FONT, (150, 100), style))
        two = R.ink_bounds(R.render_lines((300, 200), ["HE", "HE"], FONT, (150, 100), style, 1.2))
        self.assertAlmostEqual(two.height, one.height + 30 * 1.2, delta=3)
        self.assertAlmostEqual((two.y0 + two.y1) / 2, 100, delta=6)

    def test_ink_bounds_of_empty_layer_is_none_and_ignores_faint_alpha(self):
        """VK-05: a layer with nothing above alpha 32 has no ink."""
        empty = R.render((50, 50), "", FONT, (25, 25), WHITE)
        self.assertIsNone(R.ink_bounds(empty))
        faint = R.render((50, 50), "O", FONT, (25, 25), TextStyle((255, 255, 255), 20))
        self.assertIsNone(R.ink_bounds(faint))
        self.assertIsInstance(R.ink_bounds(R.render((50, 50), "O", FONT, (25, 25), WHITE)), Rect)

    def test_text_render_is_deterministic(self):
        """VK-12: the same call twice gives the same bytes."""
        args = ((200, 80), "Same", FONT, (100, 40), TextStyle((255, 255, 255), 200, (0, 0, 0), 2, TextShadow((0, 0, 0))))
        self.assertEqual(R.render(*args).tobytes(), R.render(*args).tobytes())


class TestWrapMeasure(unittest.TestCase):
    def width(self, s):
        return FONT.getlength(s)

    def test_wrap_greedy_never_exceeds_the_width(self):
        text = "one two three four five six seven eight nine ten"
        lines = R.wrap(text, FONT, 200, balance=False)
        self.assertEqual(" ".join(lines), text)
        self.assertTrue(all(self.width(ln) <= 200 for ln in lines))

    def test_wrap_puts_a_word_wider_than_the_limit_on_its_own_line(self):
        lines = R.wrap("a Supercalifragilisticexpialidocious b", FONT, 100, balance=False)
        self.assertIn("Supercalifragilisticexpialidocious", lines)

    def test_wrap_balances_two_lines(self):
        """A greedy break leaves one word on line 2; balancing makes the two lines closer in width (old `_balance`)."""
        text = "alpha beta gamma delta epsilon zeta"
        limit = self.width("alpha beta gamma delta epsilon") + 5
        greedy, bal = R.wrap(text, FONT, limit, balance=False), R.wrap(text, FONT, limit)
        self.assertEqual(len(greedy), 2)
        self.assertEqual(len(bal), 2)
        self.assertLess(abs(self.width(bal[0]) - self.width(bal[1])), abs(self.width(greedy[0]) - self.width(greedy[1])))
        self.assertTrue(all(self.width(ln) <= limit for ln in bal))

    def test_wrap_prefers_a_break_after_punctuation(self):
        """The reward moves the break: with no reward the widths alone break after the second "hhhhh"; with it the break follows the comma."""
        import vidkit.core.impl.pillow_text as module
        text = "dddddd hhhhh, hhhhh dddddd ff dddddd"
        limit = self.width(text) - 3
        self.assertEqual(R.wrap(text, FONT, limit)[0], "dddddd hhhhh,")
        saved, module.PUNCTUATION_BONUS = module.PUNCTUATION_BONUS, 0
        try:
            self.assertEqual(R.wrap(text, FONT, limit)[0], "dddddd hhhhh, hhhhh")
        finally:
            module.PUNCTUATION_BONUS = saved

    def test_wrap_empty_text_gives_one_empty_line(self):
        self.assertEqual(R.wrap("", FONT, 100), [""])

    def test_measure(self):
        w, h = R.measure(["ab", "abcdef"], FONT, 1.5)
        self.assertEqual(w, self.width("abcdef"))
        self.assertEqual(h, 2 * 30 * 1.5)
