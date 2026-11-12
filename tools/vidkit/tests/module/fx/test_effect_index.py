import re
import unittest
from pathlib import Path

import vidkit.fx  # noqa: F401  (loads the effect classes)
import vidkit.scene  # noqa: F401
from tests.contracts import concrete_subclasses
from vidkit.core import Effect

INDEX = Path(__file__).resolve().parents[3] / "docs" / "fx" / "README.md"
ID = re.compile(r"^FX-\d{2,}$")


def rows() -> list[dict[str, str]]:
    """The rows of the catalog table in docs/fx/README.md."""
    out = []
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and ID.match(cells[0]):
            out.append(dict(zip(("id", "title", "cls", "kind", "moves", "status", "ref"), cells)))
    return out


def effects() -> list[type]:
    return [c for c in concrete_subclasses(Effect) if not c.__module__.startswith("tests.")]


class TestEffectIndex(unittest.TestCase):
    def test_every_effect_class_has_a_valid_unique_id(self):
        """D-078: each effect class declares an `FX-nn` ID and a title; no two classes share an ID."""
        ids = [c.fx_id for c in effects()]
        self.assertTrue(all(ID.match(i) for i in ids), ids)
        self.assertEqual(len(ids), len(set(ids)), "an ID is used by two classes")
        self.assertTrue(all(isinstance(c.title, str) and c.title for c in effects()))

    def test_index_and_code_agree(self):
        """D-078: every installed class has an `installed` row with its ID, title and class name; every installed row has its class;
        a planned row has no class yet. Adding an effect and forgetting the index (or the reverse) fails here."""
        table, by_id = rows(), {c.fx_id: c for c in effects()}
        self.assertEqual(len({r["id"] for r in table}), len(table), "an ID appears twice in the index")
        installed = {r["id"]: r for r in table if r["status"] == "đã cài"}
        self.assertEqual(sorted(set(by_id) - set(installed)), [], "an effect class with no installed row in docs/fx/README.md")
        for fx_id, row in installed.items():
            with self.subTest(fx_id):
                self.assertIn(fx_id, by_id, "an installed row with no class")
                self.assertEqual((row["cls"].strip("`"), row["title"]), (by_id[fx_id].__name__, by_id[fx_id].title))
        for row in (r for r in table if r["status"] == "dự kiến"):
            self.assertNotIn(row["id"], by_id, f"{row['id']} has a class: mark it installed")

    def test_index_ids_run_without_gaps_or_reuse(self):
        """D-078: IDs are never renumbered: they run FX-01 up with no gap, so a removed effect keeps its row."""
        numbers = [int(r["id"][3:]) for r in rows()]
        self.assertEqual(numbers, list(range(1, len(numbers) + 1)))
