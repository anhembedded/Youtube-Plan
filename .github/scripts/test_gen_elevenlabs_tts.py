#!/usr/bin/env python3
"""Unit tests for gen_elevenlabs_tts.py (offline — zero API calls)."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from gen_elevenlabs_tts import build_stitch_context, parse_05b_items, validate_items  # noqa: E402


def _write_temp(content: str) -> str:
    fd, path = tempfile.mkstemp(suffix=".md", text=True)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return path


class TestGenElevenLabsTTS(unittest.TestCase):
    def test_single_stream_parse_and_speaker_stitch_context(self):
        md = """# 05b
## 4. Lines
### `SC-01` — Open · `T001–T003`
**`T001`** (`NARRATOR`) -> `voice/T001.mp3`
```text
[curious] Câu một.
```
**`T002`** (`HUYEN`) -> `voice/T002.mp3`
```text
Câu thoại.
```
**`T003`** (`NARRATOR`) -> `voice/T003.mp3`
```text
Câu ba.
```
"""
        path = _write_temp(md)
        try:
            layout, items = parse_05b_items(path)
        finally:
            os.remove(path)
        self.assertEqual(layout, "SINGLE_STREAM")
        self.assertEqual(len(items), 3)
        st = build_stitch_context(items, scope="speaker")
        # T003's previous_text for speaker=NARRATOR must be T001 (tag stripped), skipping HUYEN
        self.assertEqual(st[2]["previous_text"], "Câu một.")
        self.assertEqual(st[0]["next_text"], "Câu ba.")
        self.assertEqual(st[1]["previous_text"], "")

    def test_dual_tsv_parse(self):
        md = """# 05b
## 3b. Clean
| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | Line one. | `T01_b01.mp3` |
| `T02` | `B01` | Narrator | Line two. | `T02_b01.mp3` |

## 4. Clean blocks
### Beat `B01` — Open

## 4b. Expressive
```tsv
id\tpayload
T01\t[curious] Line one.
T02\tLine two.
```
"""
        path = _write_temp(md)
        try:
            layout, items = parse_05b_items(path)
        finally:
            os.remove(path)
        self.assertEqual(layout, "DUAL")
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["file"], "T01_b01.mp3")
        st = build_stitch_context(items, scope="unit")
        self.assertEqual(st[1]["previous_text"], "Line one.")

    def test_validation_blocks_banned_pause_and_vi_ipa(self):
        items = [
            {"tid": "T01", "payload": "[sighs] Bad"},
            {"tid": "T02", "payload": "[pause 1s] Bad"},
            {"tid": "T03", "payload": 'Tạp chí "/pa.ʁi/"'},
        ]
        errs = validate_items(items, lang="vi")
        self.assertEqual(len(errs), 3)
        # EN does not block inline IPA under the VI-only empirical rule
        en_errs = validate_items([items[2]], lang="en")
        self.assertEqual(en_errs, [])


if __name__ == "__main__":
    unittest.main()
