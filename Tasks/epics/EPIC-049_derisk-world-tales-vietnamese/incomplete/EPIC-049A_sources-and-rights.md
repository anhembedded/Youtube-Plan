# EPIC-049A — Chọn bản số hóa và kiểm giấy phép hình cho chủ đề đầu

**Status:** 🟡 In progress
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
- [ ] 2. (`A49`, `C1`) Mỗi hình dự kiến có giấy phép CC0 hoặc miền công cộng đã xác minh; hình nào vướng bản quyền thì cảnh báo owner.
- [ ] 3. `check_docs.py` đạt 0 lỗi.

## Resume
- **Last verified:** 2026-12-15 (lần 2: tìm hình thay thế, `SRC-579..580`): thêm bản thảo Galland, Coster 1714, Paul Lucas 1704, Gérôme 1869 (Commons, PD, độ phân giải thấp, chưa xem hình); ba tập Husson trên Internet Archive không có Aladdin. Lần 1: bảng nguồn và hình ở [Source-Rights](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Research/Aladdin-Source-Rights.md), `SRC-574..578`. Galland 1806 tập 5 (Internet Archive) và hai hình Ford (Commons, PD) có giấy phép đã đọc; Lang 1898 là tuyển tập thiếu nhi, không làm nguồn chính; chưa tìm được văn bản của Diyab.
- **Unchecked criteria:** 2 (chưa xem hình nào, độ phân giải thấp, chưa chọn hình cuối); 3 (`check_docs.py` sau khi đóng).
- **Blocker:** không. Cần owner xem các hình ứng viên (Ford 297 và 303, bản thảo Galland, Coster, Lucas, Gérôme) và chọn hướng hình.
- **Gallica (2026-12-15):** hai lần gọi tìm kiếm (SRU) trả HTTP 403, trang thử thách Cloudflare chặn truy cập tự động; không vượt chặn. Owner tự tìm trên trình duyệt hoặc dùng nguồn khác.
- **HathiTrust và Europeana (2026-12-15, `SRC-581`):** web của cả hai bị chặn 403; API Europeana chỉ trả một bản in thế kỷ 19 của BnF với quyền `NoC-OKLR` (chỉ phi thương mại). Không có ấn bản Galland đầu; ảnh BnF có thể vướng điều khoản phi thương mại.
- **Kho mở (2026-12-15, `SRC-582..583`):** Met và Cleveland có hình độ phân giải cao: daguerreotype Aleppo 1844 (4000×3153), al-Jazarī 1315 (Syria, CC0), folio Kalila wa Dimna, khắc gỗ Dalziel; mới đọc giấy phép, chưa xem hình, chưa tải vào kho.
- **Next action:** owner xem các hình ứng viên và chọn bộ hình cuối; tôi tải bản đã chọn vào thư mục video khi có kịch bản (049B); cập nhật `A49` khi đóng; cập nhật `A49` ở `Docs/README.md` §6 khi đóng.
