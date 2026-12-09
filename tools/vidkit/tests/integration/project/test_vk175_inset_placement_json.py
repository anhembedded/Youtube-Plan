import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from tests.integration.project.test_vk128_parenting_integration import REPO, main
from tests.integration.project._vk_project_fixture import write_project

ASSET = {"VA-03": "VA-03_art.png"}


def _project(root: Path, **extra) -> Path:
    layer = {"fx": "comic-panel", "kind": "inset", "picture": "VA-03", "polygon": [[0.55, 0.1], [0.95, 0.1], [0.95, 0.5], [0.55, 0.5]],
             "enter_seconds": 0.5, "enter_offset": [0.2, 0.0], "border_width_ratio": 0.0, **extra}
    write_project(root, {"scenes": [{"layers": [layer]}], "pictures": {"VA-01": {"file": "VA-01_va01.png"}, "VA-03": {"file": ASSET["VA-03"]}}}, seconds=1, assets=ASSET)
    img = Image.new("RGB", (640, 360), (200, 200, 200))
    ImageDraw.Draw(img).ellipse([300, 160, 340, 200], fill=(220, 40, 40))
    img.save(root / ASSET["VA-03"])
    return root


def _frame(root: Path, t: float) -> Image.Image:
    """Draw the frame at `t` through the real `video-frame` command and open the PNG it wrote."""
    with contextlib.redirect_stdout(io.StringIO()):
        code = main(["video-frame", str(root), "--repo", str(REPO), "--at", str(t)])
    assert code == 0
    return Image.open(next((root / "out.mkv" / "frames").glob("*.png"))).copy()


class TestVk175InsetPlacementJson(unittest.TestCase):
    def test_vk175_json_panel_placement_shows_subject_and_canvas_default_does_not(self):
        """VK-175, EPIC-044A repro: through the timeline JSON, `placement: panel` shows the red subject inside the panel at 0.9 s, the default does not."""
        with tempfile.TemporaryDirectory() as tmp:
            reds = {}
            for name, extra in (("canvas", {}), ("panel", {"placement": "panel"})):
                img = _frame(_project(Path(tmp) / f"VP-999_{name}", **extra), 0.9).convert("RGB")
                reds[name] = sum(1 for y in range(img.height) for x in range(img.width) if (lambda c: c[0] > 180 and c[1] < 90)(img.getpixel((x, y))))
            self.assertGreater(reds["panel"], 200)
            self.assertLess(reds["canvas"], reds["panel"] // 4)


    def test_regression_vk175_explicit_canvas_equals_omitted_key(self):
        """VK-175, EPIC-044B CR-2: `placement: canvas` and no `placement` draw the same pixels at start, middle and end of the slide."""
        with tempfile.TemporaryDirectory() as tmp:
            old, new = _project(Path(tmp) / "VP-999_a"), _project(Path(tmp) / "VP-999_b", placement="canvas")
            for t in (0.05, 0.25, 0.9):
                self.assertEqual(_frame(old, t).tobytes(), _frame(new, t).tobytes())
