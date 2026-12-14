"""EPIC-040E AC4: a comic scene written in `scenes.json` builds frames and `LINT-COMIC-SPLIT-ATTENTION` runs from the niche pack switch (VK-156, VK-158, VK-159, VK-161)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
NICHE = Path("Docs") / "Niches" / "DEMO_Sample"
PROJECT = NICHE / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"

LAYERS = [
    {"fx": "comic-motion", "picture": "VA-01", "motion_kind": "breath"},
    {"fx": "comic-panel", "kind": "inset", "picture": "VA-02", "polygon": [[0.55, 0.1], [0.95, 0.1], [0.95, 0.5], [0.55, 0.5]], "enter_offset": [0.2, 0], "enter_seconds": 0.4},
    {"fx": "comic-bubble", "style": "normal", "text": "Look!", "box_ratio": [0.05, 0.05, 0.4, 0.25], "tail_tip_ratio": [0.3, 0.35], "target_span": [0.3, 1.0], "span": [0.2, 2.0]},
    {"fx": "comic-sfx", "text": "POP!", "anchor_ratio": [0.5, 0.7], "span": [0.5, 1.5]},
    {"fx": "comic-manpu", "kind": "sweat", "head_center_ratio": [0.3, 0.4], "span": [0.5, 1.5]},
    {"fx": "comic-fx", "kind": "color_shift", "opacity": 0.2, "span": [0.0, 0.8]},
]


class TestComicScenesJson(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls._tmp.name) / "sample"
        shutil.copytree(SAMPLE, cls.root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        cls.env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(cls.root / "prepare.py")], check=True, env=cls.env, capture_output=True)
        cls.proj = cls.root / PROJECT
        path = cls.proj / "timeline.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        video = next(t for t in data["tracks"] if t["kind"] == "video")["clips"][0]
        for key in ("picture", "frame", "move"):
            video.pop(key)
        video["layer"] = LAYERS[0]
        cards = []
        for k, layer in enumerate(LAYERS[1:], 1):
            layer = dict(layer)
            start, end = layer.pop("span", [0.0, 2.0])
            cards.append({"id": f"K{k}", "start": start, "end": end, "layer": layer})
        next(t for t in data["tracks"] if t["kind"] == "overlay")["clips"] = cards
        path.write_text(json.dumps(data), encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def _vidkit(self, *args: str):
        return subprocess.run([sys.executable, "-m", "vidkit", *args, "--repo", str(self.root)], env=self.env, capture_output=True, text=True)

    def _pack(self, split_attention: bool) -> None:
        path = self.root / NICHE / "pack.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data.setdefault("lint", {})["split_attention"] = split_attention
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_vk156_a_comic_scene_in_a_timeline_draws_every_layer(self):
        result = self._vidkit("video-frame", str(self.proj), "--at", "1", "--info", "--json")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        text = "\n".join(m["text"] for m in json.loads(result.stdout)["messages"])
        for cls in ("MasterFrameMotionLayer", "InsetPanelLayer", "VectorSpeechBubbleLayer", "ComicSfxTextLayer", "ManpuOverlayLayer"):
            self.assertIn(cls, text)

    def test_vk161_the_niche_pack_switch_turns_the_split_attention_rule_on_and_off(self):
        self._pack(True)
        on = self._vidkit("video-build", str(self.proj), "--lint-only")
        self.assertIn("LINT-COMIC-SPLIT-ATTENTION", on.stdout + on.stderr)
        self._pack(False)
        off = self._vidkit("video-build", str(self.proj), "--lint-only")
        self.assertNotIn("LINT-COMIC-SPLIT-ATTENTION", off.stdout + off.stderr)

    def test_vk98_a_bad_comic_key_is_a_diagnostic_with_a_fix(self):
        path = self.proj / "timeline.json"
        original = path.read_text(encoding="utf-8")
        self.addCleanup(lambda: path.write_text(original, encoding="utf-8"))
        data = json.loads(original)
        next(t for t in data["tracks"] if t["kind"] == "overlay")["clips"] = [{"id": "K1", "start": 0.0, "end": 1.0, "layer": {"fx": "comic-fx", "kind": "sparkle"}}]
        path.write_text(json.dumps(data), encoding="utf-8")
        result = self._vidkit("video-frame", str(self.proj), "--at", "1", "--json")
        self.assertNotEqual(result.returncode, 0)
        error = json.loads(result.stdout)["error"]
        self.assertTrue(error["fix"])
        self.assertIn("sparkle", error["message"])


if __name__ == "__main__":
    unittest.main()
