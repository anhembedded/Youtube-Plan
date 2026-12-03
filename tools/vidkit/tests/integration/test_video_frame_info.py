"""Integration tests for `video-frame --info` and `--no-image` on the sample project (D-191 3.2, VK-107)."""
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
SAMPLE_PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


class TestVideoFrameInfo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls._tmp.name) / "sample"
        shutil.copytree(SAMPLE, cls.root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        cls.env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(cls.root / "prepare.py")], check=True, env=cls.env, capture_output=True)
        cls.proj = cls.root / SAMPLE_PROJECT
        subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", str(cls.proj), "--repo", str(cls.root)], check=True, env=cls.env, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def _run(self, *args: str, proj: Path | None = None):
        return subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(proj or self.proj), "--repo", str(self.root), *args], env=self.env, capture_output=True, text=True)

    def test_info_without_images_writes_no_png_and_gives_layers_boxes_and_pointers(self):
        """VK-107: `--at 2 --info --no-image --json` has a `frames` key with the layers, their boxes and `scenes.json#/scenes/0/...` pointers, the subtitle, and writes no PNG."""
        with tempfile.TemporaryDirectory() as out:
            r = self._run("--at", "2", "--info", "--no-image", "--out", out, "--json")
            self.assertEqual(r.returncode, 0, r.stderr)
            data = json.loads(r.stdout)
            self.assertEqual(list(Path(out).glob("*.png")), [])
            self.assertEqual(data["outputs"], [])
            (frame,) = data["frames"]
            self.assertEqual((frame["second"], frame["scene"], frame["image"]), (2.0, "SC-1", None))
            pointers = {layer["pointer"] for layer in frame["layers"]}
            self.assertIn("scenes.json#/scenes/0/layers/0", pointers)
            self.assertIn("scenes.json#/scenes/0/title", pointers)
            self.assertTrue(any(layer["box"] and len(layer["box"]) == 4 for layer in frame["layers"]))
            self.assertEqual(frame["subtitle"]["burned"], True)

    def test_info_with_images_names_the_picture_of_each_second(self):
        """VK-107: without `--no-image` the PNG is drawn and `image` names it."""
        with tempfile.TemporaryDirectory() as out:
            data = json.loads(self._run("--at", "1", "3", "--info", "--out", out, "--json").stdout)
            self.assertEqual(len(list(Path(out).glob("t*.png"))), 2)
            self.assertTrue(all(f["image"] and Path(f["image"]).is_file() for f in data["frames"]))

    def test_vk151_missing_phrase_points_to_included_group_child_span(self):
        proj = self.proj
        path = proj / "scenes.json"
        original = path.read_text(encoding="utf-8")
        self.addCleanup(lambda: path.write_text(original, encoding="utf-8"))
        child = proj / "vk151-child.json"
        self.addCleanup(child.unlink, missing_ok=True)
        main = json.loads(original)
        first = main["scenes"][0]
        first["layers"] = [{"fx": "group", "layers": [{"fx": "null", "span": [0, {"say": "nonexistent phrase xyz"}]}]}]
        child.write_text(json.dumps(first), encoding="utf-8")
        main["scenes"][0] = {"include": child.name}
        path.write_text(json.dumps(main), encoding="utf-8")
        result = self._run("--at", "1", "--json")
        self.assertNotEqual(result.returncode, 0)
        error = json.loads(result.stdout)["error"]
        self.assertEqual(error["pointer"], "/layers/0/layers/0/span/1")
        self.assertEqual(Path(error["file"]).name, child.name)

    def test_vk153_invalid_shot_in_included_scene_reports_source(self):
        """VK-153: errors in an included shot name its file and an existing JSON pointer."""
        proj = self.proj
        path = proj / "scenes.json"
        original = path.read_text(encoding="utf-8")
        self.addCleanup(lambda: path.write_text(original, encoding="utf-8"))
        child = proj / "vk153-child.json"
        self.addCleanup(child.unlink, missing_ok=True)
        main = json.loads(original)
        first = main["scenes"][0]
        first.pop("layers", None)
        first.pop("cameras", None)
        first["shots"] = [{"until": "end", "picture": {"id": "VA-01", "keys": None}}]
        child.write_text(json.dumps(first), encoding="utf-8")
        main["scenes"][0] = {"include": child.name}
        main["registry"] = {"pictures": {"VA-01": {"size": [1600, 1200]}}}
        path.write_text(json.dumps(main), encoding="utf-8")
        result = self._run("--at", "1", "--json")
        self.assertNotEqual(result.returncode, 0)
        error = json.loads(result.stdout)["error"]
        self.assertEqual(Path(error["file"]).name, child.name)
        self.assertEqual(error["pointer"], "/shots/0/picture/keys")   # exact key (EPIC-039G)
        for shots in (None, {}, [], [None], [{}], [{"until": "end", "picture": None}], [{"until": "end", "picture": {}}],
                      [{"until": "end", "card": None}], [{"until": "end", "clip": {}}], [{"until": "end", "map": None}],
                      [{"until": {"say": "hello", "plus": "oops"}}], [{"until": "end", "mood": []}],
                      [{"until": "end", "card": ["title"]}], [{"until": "end", "map": {"window": [0, 1, 0, 1]}}]):
            first["shots"] = shots
            child.write_text(json.dumps(first), encoding="utf-8")
            result = self._run("--at", "1", "--json")
            self.assertNotEqual(result.returncode, 0, shots)
            error = json.loads(result.stdout)["error"]
            self.assertEqual(Path(error["file"]).name, child.name)
            node = first
            for part in [x for x in error["pointer"].split("/") if x]:       # the pointer must exist in the file it names
                node = node[int(part)] if isinstance(node, list) else node[part]
            self.assertTrue(error["fix"])
        main["pack"] = {"transitions": {"cut": {"fx": "crossfade", "seconds": 0.1}}}
        path.write_text(json.dumps(main), encoding="utf-8")
        first["shots"] = [{"until": "end", "transition": "not-a-transition"}]
        child.write_text(json.dumps(first), encoding="utf-8")
        result = self._run("--at", "1", "--json")
        self.assertNotEqual(result.returncode, 0)
        error = json.loads(result.stdout)["error"]
        self.assertEqual((Path(error["file"]).name, error["pointer"]), (child.name, ""))
        main["pack"]["transitions"]["bad"] = None
        path.write_text(json.dumps(main), encoding="utf-8")
        first["shots"][0]["transition"] = "bad"
        child.write_text(json.dumps(first), encoding="utf-8")
        result = self._run("--at", "1", "--json")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(Path(json.loads(result.stdout)["error"]["file"]).name, child.name)
        first.pop("shots")
        first["template"] = "missing"
        main["scenes"][1] = {"name": "SC-2", "shots": [{"until": "end"}]}
        main["templates"] = {"bad": []}
        path.write_text(json.dumps(main), encoding="utf-8")
        for params in ({}, None):
            first["params"] = params
            child.write_text(json.dumps(first), encoding="utf-8")
            result = self._run("--at", "1", "--json")
            self.assertNotEqual(result.returncode, 0)
            error = json.loads(result.stdout)["error"]
            self.assertEqual((Path(error["file"]).name, error["pointer"]), (child.name, ""))
            self.assertTrue(error["fix"])
        first["template"], first["params"] = "bad", {}
        child.write_text(json.dumps(first), encoding="utf-8")
        result = self._run("--at", "1", "--json")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(Path(json.loads(result.stdout)["error"]["file"]).name, child.name)

    def test_vk153_a_shots_error_points_at_the_exact_key(self):
        """EPIC-039G: a bad key inside `shots` is reported at `<file>#/scenes/0/shots/0/picture/frame`, in the main file and in an included object; a template scene keeps the scene pointer."""
        proj, original = self.proj, (self.proj / "scenes.json").read_text(encoding="utf-8")
        self.addCleanup(lambda: (proj / "scenes.json").write_text(original, encoding="utf-8"))
        child = proj / "vk153-exact.json"
        self.addCleanup(child.unlink, missing_ok=True)
        main = json.loads(original)
        first = main["scenes"][0]
        first.pop("layers", None)
        first.pop("cameras", None)
        first["shots"] = [{"until": "end", "picture": {"id": "VA-01", "frame": [1, 2]}}]
        main["registry"] = {"pictures": {"VA-01": {"size": [1600, 1200]}}}
        main["scenes"][0] = first
        (proj / "scenes.json").write_text(json.dumps(main), encoding="utf-8")
        error = json.loads(self._run("--at", "1", "--json").stdout)["error"]
        self.assertEqual((Path(error["file"]).name, error["pointer"]), ("scenes.json", "/scenes/0/shots/0/picture/frame"))
        child.write_text(json.dumps(first), encoding="utf-8")
        main["scenes"][0] = {"include": child.name}
        (proj / "scenes.json").write_text(json.dumps(main), encoding="utf-8")
        error = json.loads(self._run("--at", "1", "--json").stdout)["error"]
        self.assertEqual((Path(error["file"]).name, error["pointer"]), (child.name, "/shots/0/picture/frame"))

    def test_vk151_a_phrase_missing_from_the_voice_in_shots_has_a_pointer_and_a_fix(self):
        """EPIC-039F AC2: a spoken moment a `shots` scene asks for and the voice lacks is an error with a JSON pointer and a fix (the scene's pointer when the layer is generated)."""
        proj, original = self.proj, (self.proj / "scenes.json").read_text(encoding="utf-8")
        self.addCleanup(lambda: (proj / "scenes.json").write_text(original, encoding="utf-8"))
        main = json.loads(original)
        first = main["scenes"][0]
        first.pop("layers", None)
        first.pop("cameras", None)
        first["shots"] = [{"until": {"say": "nonexistent phrase xyz"}, "picture": {"id": "VA-01"}}]
        main["registry"] = {"pictures": {"VA-01": {"size": [1600, 1200]}}}
        (proj / "scenes.json").write_text(json.dumps(main), encoding="utf-8")
        result = self._run("--at", "1", "--json")
        self.assertNotEqual(result.returncode, 0)
        error = json.loads(result.stdout)["error"]
        self.assertTrue(error["pointer"].startswith("/scenes/0"), error)
        self.assertTrue(error["fix"])

    def test_pointers_follow_an_included_object_and_an_included_list(self):
        """VK-107: with SC-1 in an included file holding one scene and SC-2, SC-3 in an included list the pointers are `<file>#` plus empty, `/0` and `/1`."""
        proj, original = self.proj, (self.proj / "scenes.json").read_text(encoding="utf-8")
        self.addCleanup(lambda: (proj / "scenes.json").write_text(original, encoding="utf-8"))
        self.addCleanup(shutil.rmtree, proj / "scenes", True)
        main = json.loads(original)
        first, rest = main["scenes"][0], main["scenes"][1:]
        (proj / "scenes" / "SC-1").mkdir(parents=True)
        (proj / "scenes" / "SC-1" / "scene.json").write_text(json.dumps(first), encoding="utf-8")
        (proj / "scenes" / "rest.json").write_text(json.dumps(rest), encoding="utf-8")
        main["scenes"] = [{"include": "scenes/SC-1/scene.json"}, {"include": "scenes/rest.json"}]
        (proj / "scenes.json").write_text(json.dumps(main), encoding="utf-8")
        r = self._run("--at", "1", "8", "--info", "--no-image", "--json")
        data = json.loads(r.stdout)
        self.assertEqual(r.returncode, 0, data["error"])
        first_pointers = {layer["pointer"] for layer in data["frames"][0]["layers"]}
        second_pointers = {layer["pointer"] for layer in data["frames"][1]["layers"]}
        self.assertIn("scenes/SC-1/scene.json#/layers/0", first_pointers)
        self.assertIn("scenes/SC-1/scene.json#/title", first_pointers)
        self.assertTrue(any(p and p.startswith("scenes/rest.json#/") and "/layers/" in p for p in second_pointers), second_pointers)

    def test_a_sheet_with_info_names_the_sheet_in_image(self):
        """VK-107 (review of 2026-12-01): with `--sheet --info` the `image` of each second is the sheet, not `null`."""
        with tempfile.TemporaryDirectory() as out:
            data = json.loads(self._run("--at", "1", "3", "--sheet", "--scale", "0.25", "--info", "--out", out, "--json").stdout)
            sheet = data["outputs"][0]["path"]
            self.assertEqual([f["image"] for f in data["frames"]], [sheet, sheet])

    def test_text_form_has_a_line_for_each_layer(self):
        """VK-107: without `--json` the layers are lines of text."""
        r = self._run("--at", "2", "--info", "--no-image")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("2.000s SC-1", r.stdout + r.stderr)
        self.assertIn("scenes.json#/scenes/0/title", r.stdout + r.stderr)

    def test_no_image_alone_or_with_sheet_is_an_error_with_a_fix(self):
        """VK-107: `--no-image` without `--info` draws nothing and is refused, and so is `--sheet --no-image`."""
        for args in (("--at", "1", "--no-image"), ("--at", "1", "--info", "--no-image", "--sheet")):
            r = self._run(*args, "--json")
            self.assertEqual(r.returncode, 1)
            self.assertTrue(json.loads(r.stdout)["error"]["fix"])


if __name__ == "__main__":
    unittest.main()
