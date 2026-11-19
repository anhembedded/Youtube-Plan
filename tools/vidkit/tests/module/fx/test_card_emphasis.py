import dataclasses
import unittest

from PIL import ImageChops

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Span, VidkitError
from vidkit.fx import CardLine, InfoCard, LabelCardPainter, PanelCardPainter, QuestionCard, TwoLayerCard
from vidkit.project.impl.card_factory import CardFactory
from tests.module.project.test_layer_keys import scope as base_scope


def scope():
    return dataclasses.replace(base_scope(), moment=Voice())

SIZE, SPAN = (540, 960), (1.0, 6.0)
TEXT = "WE SHOT AT TWO ENEMY AIRPLANES. WE SACRIFICED TWO COMRADES BUT ALL ARE BRAVE."
PAINTERS = (PanelCardPainter, LabelCardPainter)


class Voice:
    """Answers a spoken phrase with 4.0 s and a plain number with itself."""

    def at(self, scene, moment):
        return 4.0 if isinstance(moment, dict) else float(moment)


def drawn(card, t):
    canvas = PillowCanvas(SIZE, (20, 20, 24))
    card.draw(canvas, t, make_ctx())
    return canvas.image.convert("RGB")


def card(painter, line=None, **kw):
    return InfoCard([line or CardLine(TEXT, "body")], SPAN, painter=painter(), **kw)


class TestCardOpacityAndEmphasis(unittest.TestCase):
    def test_a_card_without_the_new_keys_draws_exactly_as_before(self):
        """VK-80: `opacity` 1 and no `emphasis` are the defaults, so a card that does not use them draws the same bytes as before, with either painter."""
        for painter in PAINTERS:
            plain = drawn(card(painter), 3.0).tobytes()
            self.assertEqual(plain, drawn(card(painter, opacity=1.0, emphasis=()), 3.0).tobytes())
            self.assertEqual(plain, drawn(card(painter, CardLine(TEXT, "body", 1.0)), 3.0).tobytes())

    def test_a_line_opacity_dims_the_text_and_a_card_opacity_dims_the_whole_card(self):
        """VK-80: a line of opacity 0.4 draws fainter text than the same line at full opacity; a card of opacity 0.5 changes the picture too; a value outside 0..1 is refused."""
        for painter in PAINTERS:
            full, dim = drawn(card(painter), 3.0), drawn(card(painter, CardLine(TEXT, "body", 0.4)), 3.0)
            self.assertIsNotNone(ImageChops.difference(full, dim).getbbox())
            self.assertIsNotNone(ImageChops.difference(full, drawn(card(painter, opacity=0.5), 3.0)).getbbox())
        with self.assertRaises(VidkitError):
            InfoCard(["x"], SPAN, opacity=1.2)

    def test_a_dim_line_on_a_paper_card_is_paler_not_translucent(self):
        """VK-80 (EPIC-018H, first trial frame of VP-011 SC-1, 2026-11-19: a line of opacity 0.4 on the paper label still looked black, because translucent ink drawn into the
        card layer replaced the paper and showed the dark frame): the darkest pixel of a dim line lies between the ink and the paper."""
        ctx = make_ctx()
        b = card(LabelCardPainter).bounds(3.0, ctx, SIZE)
        inside = (round(b.x0) + 8, round(b.y0) + 8, round(b.x1) - 8, round(b.y1) - 8)         # inside the card: the dark frame is not part of the measure
        full, dim = (drawn(c, 3.0).convert("L").crop(inside) for c in (card(LabelCardPainter), card(LabelCardPainter, CardLine(TEXT, "body", 0.4))))
        ink, paper = (round(sum(c) / 3) for c in (ctx.theme.ink, ctx.theme.paper))
        self.assertLess(full.getextrema()[0], ink + 12)
        self.assertGreater(dim.getextrema()[0], ink + (paper - ink) * 0.3)
        self.assertLess(dim.getextrema()[0], paper)

    def test_an_emphasised_phrase_changes_colour_only_from_its_second(self):
        """VK-80: before `at` the card looks as without emphasis; from `at` the phrase is drawn in another colour at full opacity and the rest is unchanged; the three card
        classes take the keys."""
        for painter in PAINTERS:
            dim = CardLine(TEXT, "body", 0.4)
            bare, lit = card(painter, dim), card(painter, dim, emphasis=[("two comrades", 4.0)])
            self.assertEqual(drawn(bare, 3.0).tobytes(), drawn(lit, 3.0).tobytes())
            self.assertNotEqual(drawn(bare, 4.5).tobytes(), drawn(lit, 4.5).tobytes())
        for cls in (QuestionCard, TwoLayerCard):
            self.assertEqual(cls([TEXT], SPAN, emphasis=[("brave", 2.0)], opacity=0.8).amount(3.0), 0.8)

    def test_a_second_emphasis_adds_to_the_first_and_the_card_is_static_between_them(self):
        """VK-80: two emphases light two phrases in turn; the stretches where the picture does not change are cut at each emphasis second."""
        c = card(LabelCardPainter, emphasis=[("brave", 5.0), ("two comrades", 3.0)])
        self.assertEqual([(s.start, s.end) for s in c.static_spans], [(1.45, 3.0), (3.0, 5.0), (5.0, 5.55)])
        self.assertEqual(len(card(LabelCardPainter).static_spans), 1)

    def test_a_phrase_that_is_not_in_the_card_is_refused(self):
        """VK-80: an emphasis phrase that no line of the card holds is a VidkitError naming the fix."""
        with self.assertRaises(VidkitError):
            card(PanelCardPainter, emphasis=[("two boats", 3.0)])

    def test_a_scene_file_gives_opacity_and_emphasis_by_seconds_or_by_voice_words(self):
        """VK-80: `opacity`, a line `opacity` and `emphasis` of an FX-07 entry in `scenes.json` reach the card; `at` is seconds or `{"say": ...}`; a bad value names the scene."""
        entry = {"fx": "FX-07", "span": [0, 5], "opacity": 0.9, "lines": ["SRC", {"text": TEXT, "style": "body", "opacity": 0.4}],
                 "emphasis": [{"text": "two comrades", "at": 3.0}, {"text": "brave", "at": {"say": "brave"}}]}
        made = CardFactory(InfoCard).make(entry, scope())
        self.assertEqual((made._opacity, [e[1] for e in made._emphasis]), (0.9, [3.0, 4.0]))      # the voice answers a spoken phrase with 4.0 s
        self.assertEqual(made._lines[1].opacity, 0.4)
        for bad in ({"opacity": 2}, {"emphasis": [{"text": "x"}]}, {"emphasis": [{"text": "nowhere", "at": 1}]}, {"lines": [{"text": "a", "opacity": 3}]}):
            with self.assertRaises(VidkitError) as cm:
                CardFactory(InfoCard).make({**entry, **bad}, scope())
            self.assertEqual(cm.exception.scene, "SC-1")


if __name__ == "__main__":
    unittest.main()
