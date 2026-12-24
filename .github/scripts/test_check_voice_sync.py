#!/usr/bin/env python3
"""Unit tests for .github/scripts/check_voice_sync.py."""

import os
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from check_voice_sync import validate_voice_sync  # noqa: E402
from check_script_safety import parse_script_lines, parse_voice_payloads  # noqa: E402
from check_voice_acting import parse_05b  # noqa: E402
from gen_elevenlabs_tts import parse_05b_items  # noqa: E402
from strip_voice_tags import parse_allow_arg, strip_all_tags  # noqa: E402

SAMPLE_SCRIPT = """# 05
## 2. Kịch bản
### Cảnh 01
- **Lời dẫn (Narration):**
  > Câu một mở đầu. `[E-01]`
  > Câu hai có nhận xét.
"""

VALID_DUAL_05B = """# 05b
## 3b. Danh mục Một tệp mỗi câu
| Mã | Cảnh | Vai | Lời | Tệp | Cue |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `SC-01` | Narrator | Câu một mở đầu. | `voice/T01_narrator_sc01.wav` | Mở |
| `T02` | `SC-01` | Narrator | Câu hai có nhận xét. | `voice/T02_narrator_sc01.wav` | Hài |

## 4. Khối TTS Sạch
**`T01`** (`SC-01`) -> `voice/T01_narrator_sc01.wav`
```text
Câu một mở đầu.
```

**`T02`** (`SC-01`) -> `voice/T02_narrator_sc01.wav`
```text
Câu hai có nhận xét.
```

## 4b. Bản gắn Audio Tags
```tsv
id\ttext
T01\tCâu một mở đầu.
T02\t[dryly] Câu hai có nhận xét.
```
"""


VALID_SINGLE_05B = """# 05b
## 4. Kịch bản Giọng đọc theo Cảnh
### `SC-01`
**`T01`** (`Narrator`) -> `voice/T01_narrator_sc01.wav`
```text
Câu một mở đầu.
```

**`T02`** (`Narrator`) -> `voice/T02_narrator_sc01.wav`
```text
[dryly] Câu hai có nhận xét.
```
"""


class TestVoiceSync(unittest.TestCase):
    def test_inserted_line_id_is_checked_in_every_voice_layout(self):
        script = "- **Lời dẫn `T01`**\n  > Câu một mở đầu.\n- **Lời dẫn `T01.1`**\n  > Câu hai có nhận xét.\n"
        for fixture in (VALID_SINGLE_05B, VALID_DUAL_05B):
            with self.subTest(dual=fixture == VALID_DUAL_05B):
                document = fixture.replace("T02", "T01.1")
                errors, stats = validate_voice_sync(document, script_text=script)
                self.assertEqual(errors, [])
                self.assertEqual(stats["sec4_count"], 2)
                _, units, *_ = parse_05b(document)
                self.assertEqual([line["tid"] for unit in units for line in unit["lines"]], ["T01", "T01.1"])
                with tempfile.TemporaryDirectory() as tmp:
                    path = Path(tmp) / "05b.md"
                    path.write_text(document, encoding="utf-8")
                    _, entries = parse_05b_items(str(path))
                self.assertEqual([entry["tid"] for entry in entries], ["T01", "T01.1"])
                self.assertIn("T01.1", parse_voice_payloads(document))
                self.assertEqual([tid for tid, _ in parse_script_lines(script)], ["T01", "T01.1"])
                drifted = script.replace("Câu hai có nhận xét.", "Câu phụ đã đổi.")
                drift_errors, _ = validate_voice_sync(document, script_text=drifted)
                self.assertTrue(any("05_SCRIPT vs 05b" in err for err in drift_errors))

    def test_valid_single_stream_with_script(self):
        errs, stats = validate_voice_sync(
            VALID_SINGLE_05B,
            allow=["dryly", "sarcastic"],
            require_expressive=True,
            max_tag_ratio=0.85,
            script_text=SAMPLE_SCRIPT,
        )
        self.assertEqual(errs, [])
        self.assertEqual(stats["mode"], "SINGLE_STREAM")
        self.assertEqual(stats["sec4_count"], 2)
        self.assertEqual(stats["tagged_lines"], 1)

    def test_single_stream_catches_banned_tag_and_allowlist(self):
        bad = VALID_SINGLE_05B.replace("[dryly]", "[whispers]")
        errs, _ = validate_voice_sync(bad, allow=["dryly", "whispers"])
        self.assertTrue(any("banned tag" in e for e in errs), errs)

        bad_allow = VALID_SINGLE_05B.replace("[dryly]", "[excited]")
        errs2, _ = validate_voice_sync(bad_allow, allow=["dryly"])
        self.assertTrue(any("outside allowlist" in e for e in errs2), errs2)

    def test_single_stream_catches_script_drift_and_over_tagging(self):
        bad_script = SAMPLE_SCRIPT.replace("Câu hai có nhận xét.", "Câu hai đã sửa khác.")
        errs, _ = validate_voice_sync(VALID_SINGLE_05B, allow=["dryly"], script_text=bad_script)
        self.assertTrue(any("05_SCRIPT vs 05b §4" in e for e in errs), errs)

        over = VALID_SINGLE_05B.replace("Câu một mở đầu.", "[dryly] Câu một mở đầu.")
        errs2, _ = validate_voice_sync(over, allow=["dryly"], max_tag_ratio=0.85)
        self.assertTrue(any("Over-tagging" in e for e in errs2), errs2)

    def test_valid_dual_profile_with_script(self):
        errs, stats = validate_voice_sync(
            VALID_DUAL_05B,
            allow=["dryly", "sarcastic"],
            require_expressive=True,
            clean_sec4=True,
            max_tag_ratio=0.85,
            script_text=SAMPLE_SCRIPT,
        )
        self.assertEqual(errs, [])
        self.assertEqual(stats["mode"], "DUAL_PROFILE")
        self.assertEqual(stats["tagged_lines"], 1)

    def test_catches_banned_tag_in_4b(self):
        bad = VALID_DUAL_05B.replace("[dryly]", "[whispers]")
        errs, _ = validate_voice_sync(bad, allow=["dryly", "whispers"], require_expressive=True)
        self.assertTrue(any("banned tag" in e for e in errs), errs)

    def test_catches_unapproved_tag_outside_allowlist(self):
        bad = VALID_DUAL_05B.replace("[dryly]", "[laughing_out_loud]")
        errs, _ = validate_voice_sync(bad, allow=["dryly", "sarcastic"], require_expressive=True)
        self.assertTrue(any("outside allowlist" in e for e in errs), errs)

    def test_catches_wording_drift_between_clean_and_4b(self):
        bad = VALID_DUAL_05B.replace("[dryly] Câu hai có nhận xét.", "[dryly] Câu hai đã sửa lời.")
        errs, _ = validate_voice_sync(bad, allow=["dryly"], require_expressive=True)
        self.assertTrue(any("stripped payload text differs" in e for e in errs), errs)

    def test_catches_filename_mismatch(self):
        bad = VALID_DUAL_05B.replace("-> `voice/T02_narrator_sc01.wav`", "-> `voice/T02_other.wav`")
        errs, _ = validate_voice_sync(bad, require_expressive=True)
        self.assertTrue(any("filename mismatch" in e for e in errs), errs)

    def test_catches_missing_id_in_4b(self):
        bad = VALID_DUAL_05B.replace("T02\t[dryly] Câu hai có nhận xét.\n", "")
        errs, _ = validate_voice_sync(bad, require_expressive=True)
        self.assertTrue(any("mismatch" in e for e in errs), errs)

    def test_catches_over_tagging(self):
        bad = VALID_DUAL_05B.replace("T01\tCâu một mở đầu.", "T01\t[dryly] Câu một mở đầu.")
        errs, _ = validate_voice_sync(bad, allow=["dryly"], require_expressive=True, max_tag_ratio=0.85)
        self.assertTrue(any("Over-tagging" in e for e in errs), errs)

    def test_catches_script_wording_drift(self):
        bad_script = SAMPLE_SCRIPT.replace("Câu hai có nhận xét.", "Câu hai hoàn toàn khác.")
        errs, _ = validate_voice_sync(VALID_DUAL_05B, allow=["dryly"], require_expressive=True, script_text=bad_script)
        self.assertTrue(any("05_SCRIPT vs 05b" in e for e in errs), errs)

    def test_section_form_of_3b_reads_like_the_table(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Docs", "Documentary-System", "scripts"))
        from tables_to_sections import convert
        as_sections = convert(VALID_DUAL_05B)
        self.assertNotEqual(as_sections, VALID_DUAL_05B)
        want = validate_voice_sync(VALID_DUAL_05B, allow=["dryly"], require_expressive=True, script_text=SAMPLE_SCRIPT)
        got = validate_voice_sync(as_sections, allow=["dryly"], require_expressive=True, script_text=SAMPLE_SCRIPT)
        self.assertEqual(want, got)
        self.assertEqual(got[0], [], got[0])

    def test_untagged_mid_sentence_and_comma_tags_preserve_punctuation_and_unicode(self):
        raw = "[lightly amused] Trường Sơn — [deadpan] và bạn không biết, [calm, serious] đúng không?"
        cleaned, found = strip_all_tags(raw)
        self.assertEqual(cleaned, "Trường Sơn — và bạn không biết, đúng không?")
        self.assertEqual(found["calm, serious"], 1)
        self.assertEqual(parse_allow_arg("calm, serious;deadpan"), ["calm, serious", "deadpan"])

    def test_mid_sentence_and_comma_tag_sync_without_allowlist(self):
        doc = """# 05b
## 3b. Danh mục Một tệp mỗi câu
| Mã | Cảnh | Vai | Lời | Tệp | Cue |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `SC-01` | Narrator | Back when a computer had its own office — and you didn't. | `voice/T01.mp3` | Wit |
| `T02` | `SC-01` | Narrator | Trường Sơn, Nguyễn Bá Tòng. | `voice/T02.mp3` | Sober |
| `T03` | `SC-01` | Narrator | Plain untagged sentence. | `voice/T03.mp3` | Plain |

## 4. Khối TTS Sạch
**`T01`** -> `voice/T01.mp3`
```text
[lightly amused] Back when a computer had its own office — [deadpan] and you didn't.
```

**`T02`** -> `voice/T02.mp3`
```text
[calm, serious] Trường Sơn, Nguyễn Bá Tòng.
```

**`T03`** -> `voice/T03.mp3`
```text
Plain untagged sentence.
```
"""
        errs, stats = validate_voice_sync(doc)
        self.assertEqual(errs, [], errs)
        self.assertEqual(stats["tagged_lines"], 2)
        errs_semi, _ = validate_voice_sync(doc, allow=parse_allow_arg("lightly amused;deadpan;calm, serious"))
        self.assertEqual(errs_semi, [], errs_semi)


if __name__ == "__main__":
    unittest.main()
