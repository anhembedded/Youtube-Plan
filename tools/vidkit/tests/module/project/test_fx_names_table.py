import re
import unittest
from pathlib import Path

from vidkit.project.models.fx_names import FX_NAMES

INDEX = Path(__file__).resolve().parents[3] / "docs" / "fx" / "README.md"


class TestFxNamesTable(unittest.TestCase):
    def test_the_names_equal_the_title_column_of_the_catalogue(self):
        """VK-149: each name is the kebab-case of the "Tên" cell of its row in `docs/fx/README.md`, and every row has a name."""
        table = {}
        for line in INDEX.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 6 and re.match(r"^FX-\d{2,}$", cells[0]):
                table[cells[0]] = cells[1].lower().replace(" ", "-")
        self.assertEqual({c: n for n, c in FX_NAMES}, table)


class TestNamesBuildTheSameScene(unittest.TestCase):
    def read(self, fx):
        import json
        import tempfile
        from vidkit.project.impl.scene_file_reader import SceneFileReader
        scene = {"name": "SC-1", "cameras": {"m": {"picture": "VA-01", "keys": [{"t": 0.0, "x": 0.5, "y": 0.5, "w": 1.0}]}},
                 "layers": [{"fx": fx, "picture": "VA-01", "dz": 0.04}], "join": {"fx": "crossfade" if fx == "micro-push" else "FX-11", "seconds": 0.4}}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "s.json"
            path.write_text(json.dumps({"pictures": {"VA-01": "a.png"}, "scenes": [scene]}), encoding="utf-8")
            return SceneFileReader().read(path, "en")

    def test_a_name_in_a_layer_and_in_a_join_reads_as_the_same_spec_as_its_code(self):
        """VK-149: `"fx": "micro-push"` and `"fx": "FX-01"` (and `crossfade`, `FX-11` in a join) give equal scene specs."""
        self.assertEqual(self.read("micro-push"), self.read("FX-01"))
