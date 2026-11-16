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

    def test_an_asset_written_as_a_sub_heading_with_bullets_is_read_like_a_table_row(self):
        """VK-20: `### VA-01 — description` with `- **Tệp:**`, `- **Nguồn:**`, `- **Giấy phép:**` gives the same record as a row; a dropped asset and an in-house asset
        work the same; only the file bullet gives files; sub-headings outside the register are ignored; the same checks report the problems."""
        text = ("### VA-98 — before the register\n- **Tệp:** `images/VA-98_x.jpg`\n## 7. Asset register\n"
                "### VA-01 — Main photo\n- **Tệp:** `images/VA-01_photo.jpg`\n- **Nguồn:** Museum A `1979.5a`\n- **Giấy phép:** Public Domain\n\n"
                "### VA-02 — (dropped: no free source)\n"
                "### VA-03 — Timeline made here\n- **Nguồn:** own work\n- **Giấy phép:** In-house\n"
                "### VA-04 — Photo\n- **File:** `images/VA-04_y.jpg`\n- **Source:** Museum D\n"
                "| VA-05 | Row: `images/VA-05_z.jpg` | Museum E | CC0 |\n## 8. Export\n### VA-99 — after\n")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "images").mkdir()
            (root / "images/VA-01_photo.jpg").write_bytes(b"x")
            (root / "images/VA-05_z.jpg").write_bytes(b"x")
            script = root / "s.md"
            script.write_text(text, encoding="utf-8")
            register = MarkdownAssetRegister()
            records = register.read(script)
            issues = register.check(records, root)
        self.assertEqual([r.id for r in records], ["VA-01", "VA-02", "VA-03", "VA-04", "VA-05"])
        self.assertEqual((records[0].files, records[0].source, records[0].licence), (("images/VA-01_photo.jpg",), "Museum A `1979.5a`", "Public Domain"))
        self.assertEqual([r.dropped for r in records], [False, True, False, False, False])
        self.assertEqual(sorted((i.id, i.message.split(" (")[0]) for i in issues), [("VA-04", "file does not exist"), ("VA-04", "licence is not recorded")])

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


def read(text: str, **kw):
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "s.md"
        script.write_text(text, encoding="utf-8")
        return MarkdownAssetRegister(**kw).read(script)


def check(text: str, files=(), **kw):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for f in files:
            (root / f).parent.mkdir(parents=True, exist_ok=True)
            (root / f).write_bytes(b"x")
        script = root / "s.md"
        script.write_text(text, encoding="utf-8")
        reg = MarkdownAssetRegister(**kw)
        return reg.check(reg.read(script), root)


HEAD = "## 7. Asset register\n"


class TestReviewFindings(unittest.TestCase):
    def test_a_row_that_looks_like_an_id_but_cannot_be_read_is_never_skipped(self):
        """VK-20 (review 2026-11-12): a row with 3 cells is an AssetError naming the line, a lowercase or bold ID is still read, a sub-heading or a code
        fence inside the register does not end it."""
        with self.assertRaises(AssetError) as cm:
            read(HEAD + "| VA-02 | `a/VA-02_x.jpg` | S |\n")
        self.assertIn("s.md:2", str(cm.exception))
        rows = read(HEAD + "| va-01 | `a/va-01_x.jpg` | S | L |\n| **VA-02** | `a/VA-02_x.jpg` | S | L |\n### Extra\n| VA-03 | `a/VA-03_x.jpg` | S | L |\n"
                    "```\n# not a heading\n```\n| VA-04 | `a/VA-04_x.jpg` | S | L |\n")
        self.assertEqual([r.id for r in rows], ["va-01", "VA-02", "VA-03", "VA-04"])
        stop = read(HEAD + "| VA-01 | `a/VA-01_x.jpg` | S | L |\n## 8. Next\n| VA-02 | `a/VA-02_x.jpg` | S | L |\n")
        self.assertEqual([r.id for r in stop], ["VA-01"])

    def test_an_id_must_end_at_a_boundary_in_the_file_name(self):
        """VK-20: asset VA-1 is not satisfied by the file VA-10_x.jpg; VA-10 is satisfied by it."""
        text = HEAD + "| VA-1 | `images/VA-10_x.jpg` | S | L |\n"
        self.assertEqual([i.message.split(" (")[0] for i in check(text, ["images/VA-10_x.jpg"])], ["no file named with the asset ID"])
        self.assertEqual(check(HEAD + "| VA-10 | `images/VA-10_x.jpg` | S | L |\n", ["images/VA-10_x.jpg"]), [])

    def test_dropped_is_decided_by_the_asset_cell_start_only(self):
        """VK-20: a row is dropped when its asset cell starts with the marker (after brackets or punctuation); the word inside a file name or later in
        the cell does not drop it, so the missing file is reported."""
        rows = read(HEAD + "| VA-01 | (dropped: no source) | — | — |\n| VA-02 | photo of a dropped sword `a/VA-02_dropped.jpg` | S | L |\n")
        self.assertEqual([r.dropped for r in rows], [True, False])

    def test_licences_that_need_no_file_are_matched_without_case_and_a_niche_may_name_them(self):
        """D-076, VK-20: `no_file_licences` is compared in lower case, so a niche's own wording works."""
        text = HEAD + "| VA-01 | drawn here | own work | Tự làm |\n"
        self.assertEqual(check(text, no_file_licences=("Tự Làm",)), [])
        self.assertEqual(len(check(text)), 1)

    def test_paths_with_spaces_duplicate_ids_and_files_outside_the_folder(self):
        """VK-20: a backticked path with spaces is found; two rows with one ID are reported; a file that is outside the video folder (`..`) is reported."""
        text = HEAD + "| VA-01 | `my dir/VA-01 x.jpg` | S | L |\n| VA-01 | `my dir/VA-01 x.jpg` | S | L |\n| VA-02 | `../VA-02_x.jpg` | S | L |\n"
        issues = check(text, ["my dir/VA-01 x.jpg"])
        self.assertEqual(sorted(i.message.split(" (")[0] for i in issues), ["file is outside the video folder", "the ID appears twice in the register"])
