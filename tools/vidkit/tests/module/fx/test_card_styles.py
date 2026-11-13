import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, VidkitError
from vidkit.fx import CardLine, InfoCard, PanelCardPainter

SIZE, SPAN = (540, 960), (1.0, 4.0)
BG = (90, 100, 110)


def drawn(card, t=3.0):
    canvas = PillowCanvas(SIZE, BG)
    card.draw(canvas, t, make_ctx())
    return canvas.image.convert("RGB")


def count(image, colour, tol=40):
    return sum(n for n, p in image.getcolors(image.width * image.height) if all(abs(a - b) <= tol for a, b in zip(p, colour)))


class TestCardStyles(unittest.TestCase):
    LINES = [CardLine("DUC PHO, 1967", "title"), CardLine("Two photographs", "strong"), CardLine("", "rule"), CardLine("US National Archives", "body"), CardLine("Objects of Asia team", "accent")]

    def test_a_styled_card_draws_the_roles_and_a_plain_card_looks_as_before(self):
        """VK-56 (owner, 2026-11-13: cards in the style of the credit card with a gold title, bold and regular lines and a divider): a card of roles draws accent-coloured
        text and a divider, stays inside the frame and is taller than the same words as plain lines; a card of plain strings draws exactly as a card of `strong` lines."""
        ctx = make_ctx()
        styled = InfoCard(self.LINES, SPAN)
        image = drawn(styled)
        box = styled.bounds(3.0, ctx, SIZE)
        self.assertTrue(0 <= box.x0 and box.x1 <= SIZE[0] and 0 <= box.y0 and box.y1 <= SIZE[1])
        self.assertGreater(count(image, ctx.theme.accent), 200)
        plain = InfoCard(["DUC PHO, 1967", "Two photographs", "US National Archives", "Objects of Asia team"], SPAN)
        self.assertGreater(styled.bounds(3.0, ctx, SIZE).y1 - styled.bounds(3.0, ctx, SIZE).y0, plain.bounds(3.0, ctx, SIZE).y1 - plain.bounds(3.0, ctx, SIZE).y0 - 1)
        same = InfoCard([CardLine("One", "strong"), CardLine("Two", "strong")], SPAN)
        self.assertEqual(drawn(same).tobytes(), drawn(InfoCard(["One", "Two"], SPAN)).tobytes())

    def test_the_text_of_a_styled_card_lists_its_words_and_a_wrong_role_is_refused(self):
        """VK-56: the card reports the words of its text lines (a divider has none); a role that does not exist is a ValueError at once."""
        self.assertEqual(InfoCard(self.LINES, SPAN).text.split()[:3], ["DUC", "PHO,", "1967"])
        with self.assertRaises(VidkitError):
            CardLine("x", "huge")
        self.assertEqual(PanelCardPainter()._as_lines(["a"])[0].style, "strong")

    def test_a_scene_file_writes_card_lines_as_strings_dividers_or_objects(self):
        """VK-56: in `scenes.json` a card line is a string, `"---"` (a divider) or `{"text", "style"}`; a wrong style names the scene."""
        from vidkit.project.impl.layer_factories import card_line
        from vidkit.project.models.video_build import SceneScope
        scope = SceneScope("SC-9", "", 4.0, SIZE, {}, {}, None, None, None, None)
        self.assertEqual(card_line("plain", scope), "plain")
        self.assertEqual(card_line("---", scope), CardLine("", "rule"))
        self.assertEqual(card_line({"text": "Title", "style": "title"}, scope), CardLine("Title", "title"))
        with self.assertRaises(VidkitError) as cm:
            card_line({"text": "x", "style": "huge"}, scope)
        self.assertEqual(cm.exception.scene, "SC-9")


if __name__ == "__main__":
    unittest.main()
