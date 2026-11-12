import tempfile
import unittest
from pathlib import Path

from vidkit.assets import AssetError, MarkdownAssetRegister

SCRIPT = """# Script

## 6. Notes
| VA-99 | not in the register | x | y |

## 7. Asset register and rights
| ID | Asset, file | Source | Licence | Checked |
| :--- | :--- | :--- | :--- | :--- |
| VA-01 | Main photo: `images/VA-01_photo.jpg` | Museum A | Public Domain | 2026-11-11 |
| VA-02 | Second: `images/VA-02_other.jpg`, drawn by `draw.py` | Museum B | CC0 | 2026-11-11 |
| VA-03 | (dropped: no free source) | — | — | — |
| VA-04 | Timeline made in the project | own work | In-house | — |
| VA-05 | Map: `images/map.jpg` | Museum C | Public Domain | — |
| VA-06 | Photo: `images/VA-06_x.jpg` | — | Public Domain | — |
| VA-07 | Photo: `images/VA-07_y.jpg` | Museum D | | — |

## 8. Export
| VA-98 | after the register | x | y |
"""


def make(tmp: Path, files=("images/VA-01_photo.jpg", "images/VA-06_x.jpg", "images/VA-07_y.jpg")) -> Path:
    for f in files:
        (tmp / f).parent.mkdir(parents=True, exist_ok=True)
        (tmp / f).write_bytes(b"x")
    script = tmp / "script.md"
    script.write_text(SCRIPT, encoding="utf-8")
    return script


class TestRegister(unittest.TestCase):
    def test_reads_only_the_register_table_with_files_sources_and_dropped_rows(self):
        """VK-20: the rows of the table under the register heading are read (not the ones above or below), with their files, source, licence and the
        dropped mark."""
        with tempfile.TemporaryDirectory() as tmp:
            records = MarkdownAssetRegister().read(make(Path(tmp)))
        self.assertEqual([r.id for r in records], ["VA-01", "VA-02", "VA-03", "VA-04", "VA-05", "VA-06", "VA-07"])
        self.assertEqual((records[1].files, records[1].source, records[1].licence), (("images/VA-02_other.jpg", "draw.py"), "Museum B", "CC0"))
        self.assertEqual([r.dropped for r in records], [False, False, True, False, False, False, False])

    def test_missing_files_wrong_names_and_missing_licences_are_reported_by_asset(self):
        """VK-20: VA-02's file is missing on disk, VA-05's file does not start with its ID, VA-06 has no source, VA-07 no licence; the dropped VA-03 and the
        in-house VA-04 (no file needed) are fine; the generator file `draw.py` named in VA-02's row is a reference and is not checked."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            issues = MarkdownAssetRegister().check(MarkdownAssetRegister().read(make(root)), root)
        self.assertEqual(sorted((i.id, i.message.split(" (")[0]) for i in issues),
                         [("VA-02", "file does not exist"), ("VA-05", "no file named with the asset ID"), ("VA-06", "source is not recorded"),
                          ("VA-07", "licence is not recorded")])

    def test_a_script_without_a_register_is_an_asset_error_with_a_fix(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "s.md"
            script.write_text("# nothing here\n", encoding="utf-8")
            with self.assertRaises(AssetError) as cm:
                MarkdownAssetRegister().read(script)
        self.assertIn("fix:", str(cm.exception))

    def test_the_words_of_a_niche_are_parameters(self):
        """D-076: another heading, another ID pattern and another word for dropped rows read the same table."""
        text = "## Sổ tài sản\n| IMG-1 | `a/IMG-1_x.png` | S | L |\n| IMG-2 | bỏ | — | — |\n"
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "s.md"
            script.write_text(text, encoding="utf-8")
            records = MarkdownAssetRegister(heading=r"sổ tài sản", id_pattern=r"IMG-\d+", dropped=("bỏ",)).read(script)
        self.assertEqual([(r.id, r.dropped) for r in records], [("IMG-1", False), ("IMG-2", True)])
