"""Module tests for `video-scenes-split` (D-178, VK-99)."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from vidkit.project.impl.cli import main
from vidkit.project.impl.scene_file_reader import SceneFileReader

REPO = Path(__file__).resolve().parents[5]
VP_022 = REPO / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "silk-road-persia-tang-nara-2026" / "produce" / "VP-022_en"


def _write_project(folder: Path, proj_id: str, lang: str = "en", scenes: str | None = None) -> None:
    data = json.loads((VP_022 / "project.json").read_text(encoding="utf-8"))
    data["id"] = proj_id
    data["name"] = proj_id
    data["lang"] = lang
    if scenes is not None:
        data.setdefault("inputs", {})["scenes"] = scenes
    (folder / "project.json").write_text(json.dumps(data), encoding="utf-8")


class TestVideoScenesSplit(unittest.TestCase):
    """VK-99: verify `video-scenes-split` round-trip, language preservation, and safety guards."""

    def test_split_keeps_the_spec_in_every_language(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proj = root / "VP-022_en"
            shutil.copytree(VP_022, proj, ignore=shutil.ignore_patterns("build"))
            reader = SceneFileReader()
            before_en = reader.read(proj / "scenes.json", "en")

            rc = main(["video-scenes-split", str(proj), "--repo", str(REPO)])
            self.assertEqual(rc, 0)
            after_en = reader.read(proj / "scenes.json", "en")
            self.assertEqual(after_en, before_en)

            vi_proj = root / "VP-999_vi"
            vi_proj.mkdir()
            _write_project(vi_proj, "VP-999", lang="vi")
            (vi_proj / "scenes.json").write_text(
                json.dumps({
                    "pictures": {"VA-01": "a.png"},
                    "scenes": [
                        {"name": "SC-1", "layers": [{"fx": "FX-07", "lines": {"$lang": {"en": ["Hello"], "vi": ["Xin chào"]}}}]},
                        {"name": "SC-2", "layers": [{"fx": "FX-01", "picture": "VA-01"}]},
                    ],
                }),
                encoding="utf-8",
            )
            before_vi_en = reader.read(vi_proj / "scenes.json", "en")
            before_vi_vi = reader.read(vi_proj / "scenes.json", "vi")
            self.assertEqual(main(["video-scenes-split", str(vi_proj), "--repo", str(REPO)]), 0)
            self.assertEqual(reader.read(vi_proj / "scenes.json", "en"), before_vi_en)
            self.assertEqual(reader.read(vi_proj / "scenes.json", "vi"), before_vi_vi)

    def test_split_refuses_twice_existing_files_and_foreign_scene_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proj = root / "VP-001_proj"
            proj.mkdir()
            _write_project(proj, "VP-001")
            (proj / "scenes.json").write_text(
                json.dumps({"scenes": [{"name": "SC-1", "layers": [{"fx": "FX-07", "lines": ["Hi"]}]}]}),
                encoding="utf-8",
            )
            self.assertEqual(main(["video-scenes-split", str(proj), "--repo", str(REPO)]), 0)
            # Splitting twice is refused
            self.assertEqual(main(["video-scenes-split", str(proj), "--repo", str(REPO)]), 1)

            # Existing file without --force is refused, --force overwrites
            proj2 = root / "VP-002_proj"
            proj2.mkdir()
            _write_project(proj2, "VP-002")
            (proj2 / "scenes.json").write_text(
                json.dumps({"scenes": [{"name": "SC-1", "layers": [{"fx": "FX-07", "lines": ["Hi"]}]}]}),
                encoding="utf-8",
            )
            (proj2 / "scenes").mkdir()
            (proj2 / "scenes" / "SC-1.json").write_text("{}", encoding="utf-8")
            self.assertEqual(main(["video-scenes-split", str(proj2), "--repo", str(REPO)]), 1)
            self.assertEqual(main(["video-scenes-split", str(proj2), "--force", "--repo", str(REPO)]), 0)

            # Foreign scene file outside project folder is refused
            foreign_proj = root / "VP-003_foreign"
            foreign_proj.mkdir()
            outside = root / "outside.json"
            outside.write_text(json.dumps({"scenes": [{"name": "SC-1", "layers": []}]}), encoding="utf-8")
            _write_project(foreign_proj, "VP-003", scenes="../outside.json")
            self.assertEqual(main(["video-scenes-split", str(foreign_proj), "--repo", str(REPO)]), 1)

    def test_split_writes_one_file_per_scene_and_keeps_other_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proj = root / "VP-004_proj"
            proj.mkdir()
            _write_project(proj, "VP-004")
            payload = {
                "pictures": {"VA-01": "a.png"},
                "camera": {"zoom": 1.1},
                "scenes": [
                    {"name": "SC-1", "layers": [{"fx": "FX-01", "picture": "VA-01"}]},
                    {"name": "SC-2", "layers": [{"fx": "FX-07", "lines": ["Bye"]}]},
                ],
            }
            (proj / "scenes.json").write_text(json.dumps(payload), encoding="utf-8")
            self.assertEqual(main(["video-scenes-split", str(proj), "--repo", str(REPO)]), 0)

            self.assertTrue((proj / "scenes" / "SC-1.json").is_file())
            self.assertTrue((proj / "scenes" / "SC-2.json").is_file())
            updated = json.loads((proj / "scenes.json").read_text(encoding="utf-8"))
            self.assertEqual(updated["pictures"], {"VA-01": "a.png"})
            self.assertEqual(updated["camera"], {"zoom": 1.1})
            self.assertEqual(updated["scenes"], [{"include": "scenes/SC-1.json"}, {"include": "scenes/SC-2.json"}])

    def test_folder_layout_keeps_the_spec_and_writes_one_folder_per_scene(self):
        """VK-102: `--layout folders` writes `scenes/<name>/scene.json` and reads back as before."""
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "VP-022_en"
            shutil.copytree(VP_022, proj, ignore=shutil.ignore_patterns("build"))
            reader = SceneFileReader()
            before = reader.read(proj / "scenes.json", "en")
            self.assertEqual(main(["video-scenes-split", str(proj), "--layout", "folders", "--repo", str(REPO)]), 0)
            self.assertEqual(reader.read(proj / "scenes.json", "en"), before)
            entries = json.loads((proj / "scenes.json").read_text(encoding="utf-8"))["scenes"]
            self.assertEqual(entries[0], {"include": f"scenes/{before.scenes[0].name}/scene.json"})
            self.assertEqual(len(list((proj / "scenes").glob("*/scene.json"))), len(before.scenes))
