import unittest

from PIL import Image

from tests.regression.fx_scenes import GOLDEN, cases
from tests.module.fx.test_effect_index import rows


class TestFxGoldenFrames(unittest.TestCase):
    def test_each_installed_effect_has_a_golden_frame_and_matches_it_exactly(self):
        """VK-13, VK-29: every installed effect of the index has a golden frame in `golden/fx/` and renders to exactly those pixels on this machine;
        and the golden can see the effect: the same frame without the effect differs from it."""
        installed = [r["id"] for r in rows() if r["status"] == "đã cài"]
        self.assertEqual(sorted(cases()), sorted(installed), "an installed effect without a golden scene, or a scene for an effect not in the index")
        for fx_id, (frame, without) in cases().items():
            with self.subTest(fx_id):
                expected = Image.open(GOLDEN / f"{fx_id}.png").convert("RGB")
                self.assertTrue(frame.tobytes() == expected.tobytes(), f"{fx_id} differs from its golden frame")
                self.assertTrue(without.tobytes() != expected.tobytes(), f"the golden of {fx_id} cannot see the effect")
