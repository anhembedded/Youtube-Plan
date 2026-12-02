"""VK-137: a vignette worked out in real numbers has more grey levels and shorter steps than the 8-bit one; the banding lint tells the two apart."""
import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx
from vidkit.core import Composition, PillowCanvasFactory, Span, VidkitError
from vidkit.fx import EffectLayer, Vignette
from vidkit.fx.impl.light_effects import Vignette as _V
from vidkit.project.impl.effect_factory import effect_spec_of
from vidkit.qa import BandingRule
from vidkit.qa.impl.banding_rule import longest_step
from vidkit.scene import Layer, LayerKind, LayeredScene


class _Dark(Layer):
    kind, source, text, span = LayerKind.IMAGE, "", "", Span(0.0, 2.0)

    def draw(self, canvas, t, ctx):
        canvas.image.paste((60, 60, 60, 255), (0, 0, *canvas.size))


def _scene(effect: Vignette) -> LayeredScene:
    return LayeredScene("S", Composition(1080, 1920, 10, 0.5), (_Dark(), EffectLayer(Span(0.0, 2.0), [effect], 1.0)))


class TestVk137Precision(unittest.TestCase):
    def test_vk137_dither_breaks_the_steps_of_a_dark_gradient(self):
        """VK-137: on a dark picture the 8-bit vignette (and the real-number one without dither) shows steps over 40 px; dither 1 cuts the longest step below 25 px (EPIC-036A M1b)."""
        img = Image.new("RGB", (1080, 1920), (60, 60, 60))
        rows = lambda e: [e.apply(img, 0.0, 0.0).convert("L").tobytes()[y * 1080:(y + 1) * 1080] for y in (240, 480, 960, 1440, 1680)]
        step = lambda e: max(longest_step(r, 255)[0] for r in rows(e))
        self.assertGreater(step(Vignette(0.5)), 40)
        self.assertGreater(step(Vignette(0.5, precision=1.0)), 40)
        self.assertLess(step(Vignette(0.5, dither=1.0)), 25)

    def test_vk137_same_image_for_the_same_seed_and_no_dither_when_off(self):
        """VK-137: dithering with the same seed and time gives the same image; with `dither` 0 there is no noise at all."""
        img, a, b = Image.new("RGB", (64, 64), (60, 60, 60)), Vignette(0.5, 1.0, 1.0, 7), Vignette(0.5, 1.0, 1.0, 7)
        self.assertEqual(a.apply(img, 0.3, 0.0).tobytes(), b.apply(img, 0.3, 0.0).tobytes())
        self.assertNotEqual(a.apply(img, 0.3, 0.0).tobytes(), Vignette(0.5, 1.0, 1.0, 8).apply(img, 0.3, 0.0).tobytes())
        self.assertEqual(Vignette(0.5, 1.0, 0.0).apply(img, 0.1, 0.0).tobytes(), Vignette(0.5, 1.0, 0.0).apply(img, 0.9, 0.0).tobytes())

    def test_vk137_float_vignette_follows_the_8_bit_one_within_two_levels_of_100(self):
        """VK-137: the real-number vignette darkens like the 8-bit one (mean difference under 1 grey level on a flat 200 picture)."""
        img = Image.new("RGB", (128, 128), (200, 200, 200))
        a, b = Vignette(0.6).apply(img, 0, 0).convert("L").tobytes(), Vignette(0.6, 1.0).apply(img, 0, 0).convert("L").tobytes()
        self.assertLess(sum(abs(x - y) for x, y in zip(a, b)) / len(a), 1.0)

    def test_vk137_banding_lint_flags_the_8_bit_vignette_and_passes_the_real_one(self):
        """VK-137: with a limit of 40 px of 1080, the 8-bit vignette on a dark picture is reported (with its levels) and the dithered one is not."""
        ctx = make_ctx(); ctx = type(ctx)(ctx.theme, ctx.fonts, ctx.reporter, ctx.text, PillowCanvasFactory())
        rule = BandingRule(ctx, 40)
        found = rule.check(_scene(Vignette(0.5)))
        self.assertEqual([f.code for f in found], ["LINT-BANDING"])
        self.assertIn("precision", found[0].message)
        self.assertEqual(rule.check(_scene(Vignette(0.5, dither=1.0))), [])

    def test_vk137_effect_numbers_accept_float_and_name_the_fix_for_a_bad_one(self):
        """VK-137: `"precision": "float"` means 1 in an effect; a word that is not a number names the fix."""
        self.assertEqual(effect_spec_of({"name": "vignette", "precision": "float"}, "p").get("precision", 0.0), 1.0)
        with self.assertRaises(VidkitError) as c:
            effect_spec_of({"name": "vignette", "precision": "high"}, "/p")
        self.assertIn("float", c.exception.fix)

    def test_vk137_longest_step_ignores_flat_areas_and_noise(self):
        """VK-137: a flat row and a row that changes by more than one level have no step; a one-level staircase has."""
        self.assertEqual(longest_step(bytes([30] * 100)), (0, 0))
        self.assertEqual(longest_step(bytes([10] * 20 + [40] * 20 + [10] * 20)), (0, 0))
        self.assertEqual(longest_step(bytes([30] * 10 + [31] * 30 + [32] * 10)), (0, 0))          # only three runs: not a staircase
        self.assertEqual(longest_step(bytes([30] * 10 + [31] * 30 + [32] * 20 + [33] * 10)), (30, 4))


if __name__ == "__main__":
    unittest.main()
