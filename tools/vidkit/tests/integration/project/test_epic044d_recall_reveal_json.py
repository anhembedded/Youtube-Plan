"""EPIC-044D: a Recall answer reveals on cue with `diagonal_split` and `split_keys` (VK-170) and holds still after the peel, using only existing layers."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from tests.integration.project.test_vk128_parenting_integration import REPO, main
from tests.integration.project._vk_project_fixture import write_project

ASSETS = {"VA-03": "VA-03_question.png", "VA-04": "VA-04_answer.png"}
ANSWER = (30, 120, 70)
QUESTION = (40, 60, 160)


def _recall_project(root: Path, cue: float = 1.0, peel: float = 0.2) -> Path:
    """One 3 s card: the question, then from `cue` the answer peels in over `peel` s and stays."""
    pics = {"VA-01": {"file": "VA-01_va01.png"}, "VA-03": {"file": ASSETS["VA-03"]}, "VA-04": {"file": ASSETS["VA-04"]}}
    layer = {"fx": "comic-panel", "kind": "diagonal_split", "pictures": ["VA-03", "VA-04"], "gutter_width_ratio": 0.0,
             "split_keys": [{"at": 0.0, "split_top_x": 1.0, "split_bottom_x": 1.0, "easing": "linear"},
                            {"at": cue, "split_top_x": 1.0, "split_bottom_x": 1.0, "easing": "ease_in_out"},
                            {"at": cue + peel, "split_top_x": 0.0, "split_bottom_x": 0.0}]}
    write_project(root, {"scenes": [{"layers": [layer]}], "pictures": pics}, seconds=3, assets=ASSETS)
    Image.new("RGB", (1920, 1080), QUESTION).save(root / ASSETS["VA-03"])
    ans = Image.new("RGB", (1920, 1080), ANSWER)
    ImageDraw.Draw(ans).rectangle([600, 400, 1300, 600], fill=(250, 250, 250))
    ans.save(root / ASSETS["VA-04"])
    return root


def _frame(root: Path, t: float) -> Image.Image:
    with contextlib.redirect_stdout(io.StringIO()):
        assert main(["video-frame", str(root), "--repo", str(REPO), "--at", str(t), "--scale", "0.1"]) == 0
    return Image.open(next((root / "out.mkv" / "frames").glob("*.png"))).convert("RGB").copy()


def _has(img: Image.Image, rgb: tuple[int, int, int]) -> bool:
    return any(img.getpixel((x, y)) == rgb for x in range(0, img.width, 4) for y in range(24, img.height, 4))


class TestEpic044dRecallRevealJson(unittest.TestCase):
    def test_epic044d_answer_appears_only_after_the_cue_and_text_does_not_move_after_the_peel(self):
        """EPIC-044D CR-1, CR-2: no answer pixel before the cue, the peel is in progress mid-way, and two frames after the peel are identical."""
        with tempfile.TemporaryDirectory() as tmp:
            root = _recall_project(Path(tmp) / "VP-999_recall")
            before = _frame(root, 0.9)
            self.assertTrue(_has(before, QUESTION))
            self.assertFalse(_has(before, ANSWER))
            mid = _frame(root, 1.1)
            self.assertTrue(_has(mid, QUESTION) and _has(mid, ANSWER))
            after_a, after_b = _frame(root, 1.5), _frame(root, 2.8)
            self.assertFalse(_has(after_a, QUESTION))
            self.assertEqual(after_a.tobytes(), after_b.tobytes())
