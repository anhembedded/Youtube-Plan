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
- 🟢 Khi hai tài liệu của AMN-16 lệch nhau, bản mới hơn thắng.
- Cổng duyệt: Cổng 0 đến Cổng 6 (2026-12-21) thay `QG`/`HG` và đứng trên `DG0`–`DG7`.
- Hình: mặc định ảnh tĩnh comic-panel; donghua 3D chỉ chạy khi chủ kênh ra lệnh riêng.
- Không overlay chữ khai AI trên khung hình; khai ở mô tả và màn cuối.
- Short: Story Narrative Trailer 60–90 s (chỉ đạo này mới hơn mốc 30–45 s).
- Git của AMN-16: branch và pull request, không push thẳng `main`.

## 3. Consequences
- Ba tệp `rules/04`–`06` gộp vào `rules/01` và `rules/03`; bảng rule vắn tắt gộp vào Production-Standard; bộ kit và rule donghua gộp vào một tệp quy trình.

## 4. Chưa giải quyết (cần owner nói riêng)
- ❔ Git của AMN-16 trái với `CLAUDE.md` (push thẳng `main`, không pull request). Theo thứ tự ưu tiên, quyết định này không sửa được `CLAUDE.md`.
- ❔ Tài liệu 2026-12-21 nhắc TikTok, còn D-046 đã bỏ TikTok. Đăng lên TikTok vẫn cần owner duyệt.
- ❔ Việc giữ nguyên bản tiếng Nhật, series *Làm Đĩ*, nhánh donghua và tên kênh trong tài liệu **không** phải là duyệt tạo kênh, đăng công khai hay chi tiền.
