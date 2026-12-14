"""EPIC-044C: a foreground slab (door or pillar plate with alpha) hides a hard cut using only existing layers, with the overlay split at the cut (TL-06)."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tests.integration.project._vk_project_fixture import write_project
from tests.integration.project.test_vk128_parenting_integration import REPO, main

SLAB = (30, 22, 20)
ASSETS = {"VA-03": "VA-03_b.png", "VA-04": "VA-04_slab.png"}


def _occlusion_project(root: Path, cover: bool = True) -> Path:
    """Two 1 s pictures (blue, red) cut at 1.0 s; a canvas-sized slab slides in over 0.6 to 1.0 s and out over 1.0 to 1.4 s, motion continuous at the cut."""
    pics = {"VA-01": {"file": "VA-01_va01.png"}, "VA-03": {"file": ASSETS["VA-03"]}, "VA-04": {"file": ASSETS["VA-04"]}}
    write_project(root, {"scenes": [{"layers": []}, {"layers": []}], "pictures": pics}, seconds=1, assets=ASSETS)
    Image.new("RGB", (1920, 1080), (200, 80, 60)).save(root / ASSETS["VA-03"])
    Image.new("RGBA", (1920, 1080), (*SLAB, 255 if cover else 0)).save(root / ASSETS["VA-04"])
    slab = {"fx": "comic-motion", "picture": "VA-04", "motion_kind": "static"}
    tl = json.loads((root / "timeline.json").read_text(encoding="utf-8"))
    tl["tracks"][0]["clips"][1]["picture"] = "VA-03"
    # key times are seconds from the start of the overlay clip itself (timeline design 4.6, VK-166): the entering slab starts at its clip start, 0.6 s into the scene
    enter = {**slab, "keys": [{"t": 0.0, "x": 1920.0, "ease": "linear"}, {"t": 0.4, "x": 0.0}]}
    leave = {**slab, "keys": [{"t": 0.0, "x": 0.0, "ease": "linear"}, {"t": 0.4, "x": -1920.0}]}
    tl["tracks"].insert(1, {"name": "slab", "kind": "overlay", "clips": [{"id": "PL1", "start": 0.6, "duration": 0.4, "layer": enter}, {"id": "PL2", "start": 1.0, "duration": 0.4, "layer": leave}]})
    (root / "timeline.json").write_text(json.dumps(tl), encoding="utf-8")
    return root


def _frame(root: Path, t: float) -> Image.Image:
    with contextlib.redirect_stdout(io.StringIO()):
        assert main(["video-frame", str(root), "--repo", str(REPO), "--at", str(t), "--scale", "0.1"]) == 0
    return Image.open(next((root / "out.mkv" / "frames").glob("*.png"))).convert("RGB").copy()


def _colours(img: Image.Image) -> set[tuple[int, int, int]]:
    return {img.getpixel((x, y)) for x in range(0, img.width, 8) for y in range(24, img.height, 8)}


class TestEpic044cOcclusionJson(unittest.TestCase):
    def test_epic044c_slab_hides_the_cut_and_the_pictures_show_either_side(self):
        """EPIC-044C CR-1: the frame just before and the frame on the cut are fully the slab; before the slab the blue picture shows, after it the red one."""
        with tempfile.TemporaryDirectory() as tmp:
            root = _occlusion_project(Path(tmp) / "VP-999_occl")
            for t in (0.98, 1.0):
                self.assertEqual(_colours(_frame(root, t)), {SLAB}, t)
            self.assertIn((40, 60, 80), _colours(_frame(root, 0.62)))
            self.assertIn((200, 80, 60), _colours(_frame(root, 1.38)))

    def test_epic044c_transparent_plate_does_not_hide_the_cut(self):
        """EPIC-044C: with a fully transparent plate (a missing matte) the cut is still visible, so the cover is the plate's alpha and not the layer itself."""
        with tempfile.TemporaryDirectory() as tmp:
            root = _occlusion_project(Path(tmp) / "VP-999_nomatte", cover=False)
            self.assertNotIn(SLAB, _colours(_frame(root, 1.0)))
