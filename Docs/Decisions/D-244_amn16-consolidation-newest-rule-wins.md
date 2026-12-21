# D-244 — AMN-16: gộp luật, xung đột thì lấy bản mới nhất

**Scope:** tài liệu của ngách [AMN-16](../Niches/AMN-16_World-Tales-Retold-Vietnamese/Niche.md); không áp dụng sang ngách khác
**Date:** 2026-12-21
**Status:** Accepted
**Decided by:** The owner: *"dọn cho kéo nhé, cái nào xung đột thì lấy cái mới nhất"*
**Supersedes / superseded by (optional):** thay phần cổng duyệt của D-228 và D-237 cho AMN-16
**Answers (optional):** none

## 1. Context
- ✅ Ngách có luật chồng nhau: bốn hệ cổng duyệt, hai quy trình hình, sáu tài liệu donghua trùng nhau, ba tệp luật không được trỏ tới (đọc ngày 2026-12-21).

## 2. Decision
- 🟢 Owner: khi dọn AMN-16, cái nào xung đột thì lấy cái mới nhất. Owner chỉ nói nguyên tắc này.
- 🟢 Owner: *"KO chốt độ dài nhé tùy vidoe thui"*. Short của AMN-16 không có mốc độ dài cố định; mỗi video tự chốt. Thay mốc 60–90 s của D-237 và mốc 30–45 s của bảng rule cũ.

- 🟢 Owner: *"chỉnh lại dir giống các ngách khác đi, ko chơi kiểu tải từ driver nữa"*. Video nằm ở `Videos/<slug>/` theo khung chuẩn; source và media nằm trong repo (D-028), không để trên Drive.

- 🟢 Owner (2026-12-22): *"cái đó là góc nhìn, cá tính của kênh"*. Người dẫn được bình, nêu chính kiến và rút ý cuối cảnh; bỏ luật cấm của bảng rule cũ.

Trợ lý áp dụng nguyên tắc như sau, owner chưa xác nhận từng điểm:
- Cổng duyệt: Cổng 0 đến Cổng 6 (2026-12-21) thay `QG`/`HG` và đứng trên `DG0`–`DG7`.
- Hình: mặc định ảnh tĩnh comic-panel; donghua 3D chỉ chạy khi chủ kênh ra lệnh riêng.
- Không overlay chữ khai AI trên khung hình, kể cả chỗ D-226 yêu cầu chú thích; khai ở mô tả và màn cuối.

## 3. Consequences
- Ba tệp `rules/04`–`06` gộp vào `rules/01` và `rules/03`; bảng rule vắn tắt gộp vào Production-Standard; bộ kit và rule donghua gộp vào một tệp quy trình.

## 4. Chưa giải quyết (cần owner nói riêng)
- ❔ Git: tài liệu AMN-16 đòi branch và pull request, `CLAUDE.md` đòi push thẳng `main`. `CLAUDE.md` đang thắng.
- ❔ Tài liệu 2026-12-21 nhắc TikTok, còn D-046 đã bỏ TikTok. D-046 đang thắng.
- ❔ Việc giữ nguyên bản tiếng Nhật (hiến pháp, bất biến 6), series *Làm Đĩ*, nhánh donghua và tên kênh trong tài liệu **không** phải là duyệt tạo kênh, đăng công khai hay chi tiền.
