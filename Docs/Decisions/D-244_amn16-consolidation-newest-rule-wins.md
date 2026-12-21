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

Trợ lý áp dụng nguyên tắc như sau, owner chưa xác nhận từng điểm:
- Cổng duyệt: Cổng 0 đến Cổng 6 (2026-12-21) thay `QG`/`HG` và đứng trên `DG0`–`DG7`.
- Hình: mặc định ảnh tĩnh comic-panel; donghua 3D chỉ chạy khi chủ kênh ra lệnh riêng.
- Không overlay chữ khai AI trên khung hình, kể cả chỗ D-226 yêu cầu chú thích; khai ở mô tả và màn cuối.

## 3. Consequences
- Ba tệp `rules/04`–`06` gộp vào `rules/01` và `rules/03`; bảng rule vắn tắt gộp vào Production-Standard; bộ kit và rule donghua gộp vào một tệp quy trình.

## 4. Chưa giải quyết (cần owner nói riêng)
- ❔ Độ dài Short: 60–90 s (`28305643`, 2026-12-16 22:37) hay 30–45 s (`d5c71319`, 23:24; chép lại ở `8c7b2877`, 2026-12-17). Mốc 30–45 s vào repo sau, nhưng tài liệu cấp kênh vẫn ghi 60–90 s. Chưa đổi.
- ❔ Git: tài liệu AMN-16 đòi branch và pull request, `CLAUDE.md` đòi push thẳng `main`. `CLAUDE.md` đang thắng.
- ❔ Tài liệu 2026-12-21 nhắc TikTok, còn D-046 đã bỏ TikTok. D-046 đang thắng.
- ❔ Việc giữ nguyên bản tiếng Nhật (hiến pháp, bất biến 6), series *Làm Đĩ*, nhánh donghua và tên kênh trong tài liệu **không** phải là duyệt tạo kênh, đăng công khai hay chi tiền.
