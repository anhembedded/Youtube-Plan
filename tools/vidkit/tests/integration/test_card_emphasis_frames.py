import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.project import main

ROOT = Path(__file__).resolve().parents[4]
VIDEO = ROOT / "Docs" / "Niches" / "AMN-13_Vietnam-War-Vietnamese-Eyes" / "Videos" / "gulf-of-tonkin-1964" / "produce" / "VP-011_en"


def reddest(image: Image.Image, box) -> int:
    return max(r - (g + b) // 2 for r, g, b in image.convert("RGB").crop(box).getdata())


class TestCardEmphasisFrames(unittest.TestCase):
    def test_the_quotation_of_the_short_is_dim_at_first_and_its_phrase_lights_up_later(self):
        """VK-80 (EPIC-018H): in the real build of VP-011 the San Miguel quotation card is pale next to its source line at 1.5 s, and at 5.0 s the emphasised phrase is drawn in
        the accent colour while the 1.5 s frame has no accent-coloured text in the quotation."""
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["video-frame", str(VIDEO), "--at", "1.5", "5.0", "--out", tmp, "--repo", str(ROOT)]), 0)
            early, late = (Image.open(Path(tmp) / f"t{t}.png") for t in ("0001.500", "0005.000"))
            label, quote = (130, 615, 950, 705), (130, 735, 950, 985)
            self.assertGreater(min(early.convert("L").crop(quote).getdata()), min(early.convert("L").crop(label).getdata()) + 40)
            self.assertLess(reddest(early, quote), 40)
            self.assertGreater(reddest(late, quote), 60)


if __name__ == "__main__":
    unittest.main()
