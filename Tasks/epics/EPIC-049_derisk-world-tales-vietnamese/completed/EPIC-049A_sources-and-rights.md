# EPIC-049A — Chọn bản số hóa và kiểm giấy phép hình cho chủ đề đầu

**Status:** ✅ Done (2026-12-15)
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
- [x] 1. (`A49`, `R-52`) Có bảng bản số hóa đã chọn, kèm trang giấy phép đã đọc và lưu ở `Docs/Evidence/` (2026-12-15, `SRC-574..578`, [Source-Rights](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Aladdin-Source-Rights.md)). Còn mở: bản Galland đầu và văn bản của Diyab.
- [x] 2. (`A49`, `C1`) Mỗi hình dự kiến có giấy phép CC0 hoặc miền công cộng đã xác minh; hình nào vướng bản quyền thì cảnh báo owner (2026-12-15: owner chọn hình 01, 04, 09, 10, 12; [Source-Rights §3](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Aladdin-Source-Rights.md); hình BnF bị loại).
- [x] 3. `check_docs.py` đạt 0 lỗi (2026-12-15).

## Resume
- **Last verified:** 2026-12-15: xong. Owner chọn hình 01, 04, 09, 10, 12 (bảng ở Aladdin-Source-Rights §3); giấy phép đã đọc ở `SRC-574..583`. Gallica và HathiTrust chặn truy cập tự động; ảnh BnF bị loại vì điều khoản phi thương mại.
- **Unchecked criteria:** không.
- **Blocker:** không. Còn mở, chuyển sang [EPIC-049B](../incomplete/EPIC-049B_pilot-brief-and-script.md): ấn bản Galland đầu, văn bản của Diyab, hình 09 và 10 chỉ 467 đến 915 px.
- **Next action:** không; xem 049B.
