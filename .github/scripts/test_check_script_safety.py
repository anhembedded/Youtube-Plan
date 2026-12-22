#!/usr/bin/env python3
"""Unit tests for check_script_safety.py (YouTube EDSA / Ad-Friendly screen)."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from check_script_safety import audit_safety  # noqa: E402


def _write_temp(content: str) -> str:
    fd, path = tempfile.mkstemp(suffix=".md", text=True)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return path


class TestCheckScriptSafety(unittest.TestCase):
    def test_respectful_literary_suicide_passes_without_fail(self):
        sc = """## Cảnh 20
- **Lời dẫn `T01` · NGƯỜI DẪN** (`DẪN` · 1/3 · nghỉ 0,45 s)
  > Một đoạn mở đầu sạch sẽ và dài vừa đủ để vượt qua cửa sổ ba mươi giây ban đầu. """ + ("Một hai ba bốn năm. " * 20) + """
- **Lời dẫn `T02` · NGƯỜI DẪN** (`DẪN` · 1/3 · nghỉ 1,4 s)
  > Chiều hôm sau, người nhà báo tin: Lưu đã tự kết liễu đời mình.
"""
        vo = """**`T02`** (`NGƯỜI DẪN`) -> `voice/T02.wav`
```text
[sober] Chiều hôm sau, người nhà báo tin: Lưu đã tự kết liễu đời mình.
```
"""
        ps, pv = _write_temp(sc), _write_temp(vo)
        try:
            fails, warns, infos = audit_safety(ps, pv, lang="vi")
        finally:
            os.remove(ps)
            os.remove(pv)
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])
        self.assertTrue(any("self_harm" in i and "T02" in i for i in infos))

    def test_blocks_meme_or_humor_tag_on_suicide(self):
        sc = """## Cảnh 01
- **Lời dẫn `T01` · NGƯỜI DẪN** (`DẪN` · 1/3 · nghỉ 0,45 s)
  > Hắn tự tử bằng cách đăng xuất khỏi cuộc đời.
- **Lời dẫn `T02` · NGƯỜI DẪN** (`DẪN` · 1/3 · nghỉ 0,45 s)
  > Nàng đã tự kết liễu đời mình.
"""
        vo = """**`T02`** (`NGƯỜI DẪN`) -> `voice/T02.wav`
```text
[chuckles] Nàng đã tự kết liễu đời mình.
```
"""
        ps, pv = _write_temp(sc), _write_temp(vo)
        try:
            fails, _, _ = audit_safety(ps, pv, lang="vi")
        finally:
            os.remove(ps)
            os.remove(pv)
        self.assertEqual(len(fails), 2)
        self.assertTrue(all("SS-02" in f for f in fails))

    def test_warns_sensitive_term_in_opening_30s(self):
        sc = """## `B01`
- **Lời dẫn `T02` · NGƯỜI DẪN** (nghỉ sau 0,3 s)
  > Mười năm sau cô ở sau cánh cửa nhà thổ!
"""
        ps = _write_temp(sc)
        try:
            fails, warns, _ = audit_safety(ps, lang="vi")
        finally:
            os.remove(ps)
        self.assertEqual(fails, [])
        self.assertTrue(any("SS-03" in w and "nhà thổ" in w for w in warns))


if __name__ == "__main__":
    unittest.main()
