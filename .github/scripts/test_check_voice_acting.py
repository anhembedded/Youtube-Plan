#!/usr/bin/env python3
"""Unit tests for check_voice_acting.py (Common VA-C01..06 & AMN-16 profile)."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from check_voice_acting import audit  # noqa: E402


def _write_temp(content: str) -> str:
    fd, path = tempfile.mkstemp(suffix=".md", text=True)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return path


class TestCheckVoiceActing(unittest.TestCase):
    def _run(
        self,
        md_05b: str,
        md_05: str | None = None,
        profile: str = "common",
        audition_ids: set[str] | None = None,
    ):
        p5b = _write_temp(md_05b)
        p5 = _write_temp(md_05) if md_05 is not None else None
        try:
            return audit(p5b, p5, profile=profile, audition_ids=audition_ids)
        finally:
            os.remove(p5b)
            if p5:
                os.remove(p5)

    def test_clean_single_stream_passes_common(self):
        md = """# 05b
- **Audio Tags dùng:** curious, sober.

## 1. Config
| Vai | Tone | Sub | Voice ID |
| :--- | :--- | :--- | :--- |
| NARRATOR | calm | white | ID1 |

### 1b. Brief
Cảnh 2 là vùng không đùa.

## 4. Lines
### `SC-01` — Open · `T001`
**`T001`** (`NARRATOR`) -> `voice/T001.wav`
```text
[curious] Hello world.
```
### `SC-02` — Serious · `T002`
**`T002`** (`NARRATOR`) -> `voice/T002.wav`
```text
[sober] Quiet moment.
```
"""
        fails, warns, _ = self._run(md)
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])

    def test_catches_merged_role_and_banned_and_sfx_and_no_humor(self):
        md = """# 05b
- **Audio Tags dùng:** chuckles, sighs, light rain, window.

## 1. Config
| Vai | Tone | Sub | Voice ID |
| :--- | :--- | :--- | :--- |
| A, B | side | gray | ID1 |

### 1b. Brief
Cảnh 1 là vùng không đùa.

## 4. Lines
### `SC-01` — Tragedy · `T001–T003`
**`T001`** (`A`) -> `voice/T001.wav`
```text
[chuckles] Not okay here.
```
**`T002`** (`B`) -> `voice/T002.wav`
```text
[sighs] [light rain] Bad tag.
```
**`T003`** (`A`) -> `voice/T003.wav`
```text
[pause 1s] Also bad.
```
"""
        fails, _, _ = self._run(md)
        joined = "\n".join(fails)
        self.assertIn("VA-C01", joined)
        self.assertIn("VA-C02", joined)
        self.assertIn("VA-C03", joined)
        self.assertIn("VA-C06", joined)
        # Ensure substring false-positive 'wind' in 'window' does not trigger SFX check
        self.assertNotIn("[window]", joined)

    def test_amn16_profile_flags_untested_and_abrupt_shift(self):
        md = """# 05b
## 4. Lines
### `SC-01` — Test · `T001–T002`
**`T001`** (`NARRATOR`) -> `voice/T001.wav`
```text
[chuckles] Funny line.
```
**`T002`** (`NARRATOR`) -> `voice/T002.wav`
```text
[sad] [whimsical] Sudden sad line.
```
"""
        _, warns, _ = self._run(md, profile="amn16")
        joined = "\n".join(warns)
        self.assertIn("VA-N16-01", joined)
        self.assertIn("whimsical", joined)
        self.assertIn("VA-N16-03", joined)

    def test_dual_tsv_maps_beats_for_local_no_humor_check(self):
        md = """# 05b
## 0. Brief
- **Strict `NO-HUMOR ZONE`:** `B02`

## 3b. Clean
| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | Light line. | `T01.mp3` |
| `T02` | `B02` | Narrator | Somber line. | `T02.mp3` |

## 4. Clean blocks
### Beat `B01` — Opening
### Beat `B02` — Tragedy

## 4b. Expressive
```tsv
id\tpayload
T01\t[chuckles] Light line.
T02\t[chuckles] Somber line.
```
"""
        fails, _, infos = self._run(md, profile="common")
        self.assertIn("units=2", "\n".join(infos))
        joined_fails = "\n".join(fails)
        self.assertIn("VA-C06", joined_fails)
        self.assertIn("B-02 T02", joined_fails)
        self.assertNotIn("B-01 T01", joined_fails)

    def test_va_c07_catches_missing_audition_tag_family(self):
        md = """# 05b
## 4. Lines
### `SC-01` — Open · `T001–T003`
**`T001`** (`NARRATOR`) -> `voice/T001.wav`
```text
[dryly] Dry line.
```
**`T002`** (`NARRATOR`) -> `voice/T002.wav`
```text
[chuckles] Light laugh line.
```
**`T003`** (`NARRATOR`) -> `voice/T003.wav`
```text
[warmly] Warm close.
```
"""
        # Missing laugh/reaction (T002) -> FAIL VA-C07
        fails_miss, _, _ = self._run(md, audition_ids={"T001", "T003"})
        self.assertTrue(any("VA-C07" in f and "laugh/reaction" in f for f in fails_miss))
        # Covering all 3 families -> PASS
        fails_ok, _, infos_ok = self._run(md, audition_ids={"T001", "T002", "T003"})
        self.assertEqual(fails_ok, [])
        self.assertTrue(any("covers all 3" in i for i in infos_ok))


if __name__ == "__main__":
    unittest.main()
