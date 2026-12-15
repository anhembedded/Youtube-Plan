# EPIC-049A — Chọn bản số hóa và kiểm giấy phép hình cho chủ đề đầu

**Status:** 🔵 Backlog
**Task type:** Research
**Reasoning demand:** High
**Readiness:** Draft — chưa mở; cần chốt chủ đề đầu với owner
**Source:** [D-223](../../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)
**Risk:** 🔴
**Size:** S
**Epic:** [EPIC-049](../README.md)
**Gate:** De-risk
**Depends on:** [D-223](../../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)

---

## 1. Context and problem
Giả định `A49`: bản số hóa của Galland, Lane và tranh minh họa có giấy phép dùng được ([Discover §6a](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Discover.md)). Hạn chế đã ghi: chưa xác minh được bản Gutenberg, chưa đọc bài Marzolph.

## 3. Acceptance criteria
- [ ] 1. (`A49`, `R-52`) Có bảng bản số hóa đã chọn, kèm trang giấy phép đã đọc và lưu ở `Docs/Evidence/`.
- [ ] 2. (`A49`, `C1`) Mỗi hình dự kiến có giấy phép CC0 hoặc miền công cộng đã xác minh; hình nào vướng bản quyền thì cảnh báo owner.
- [ ] 3. `check_docs.py` đạt 0 lỗi.
