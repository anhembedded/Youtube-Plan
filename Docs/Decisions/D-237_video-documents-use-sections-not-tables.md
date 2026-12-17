# D-237 — Hồ sơ video dùng mục và gạch đầu dòng, không dùng bảng Markdown

**Scope:** các mẫu hồ sơ video `01`–`08`, `05b`, `06b`, `TRACKING`, `Results`, `DECISIONS`, `Publish-Pack` trong `Docs/Documentary-System/common/artifact-templates/`; video mở từ ngày này
**Date:** 2026-12-17
**Status:** Accepted
**Decided by:** The owner: *"sửa các file templet 00 -> 08 giúp tui đi, là không dùng mảng nữa, mà hãy dùng section với sub section ... để dễ đọc và sửa ở chế độ code ... chỉ áp dụng cho video helicopter-landing-zones-as-traps-vietnam-war"* (chat, 2026-12-17). Dịch: đổi mẫu hồ sơ từ bảng sang mục và tiểu mục, dễ đọc và sửa trong trình soạn mã; các video đã tạo giữ nguyên.
**Supersedes / superseded by (optional):** none
**Answers (optional):** none

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã kiểm, kèm ngày |
| 🟢 Owner decision | do owner quyết định |

## 1. Context
- ✅ Bảng rộng nằm trên một dòng dài mỗi hàng, khó đọc và khó sửa trong trình soạn mã (owner, 2026-12-17).
- ✅ Mẫu `06` có 10 cột; một shot dài hơn 1.000 ký tự trên một dòng (đọc từ `06_VISUAL_STORYBOARD.template.md`, 2026-12-17).
- ✅ Các bộ kiểm tra `check_voice_sync.py`, `storyboard_html.py`, `prepublish.py` và `check_docs.py` đọc bảng; reviewer độc lập xác nhận chúng đọc ra cùng kết quả trên 56 tệp giọng đọc và 47 storyboard thật sau khi đổi dạng (2026-12-17).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Giữ bảng | Không phải sửa công cụ | Khó sửa trong trình soạn mã | Owner |
| **B. Mục và gạch đầu dòng, công cụ đọc cả hai dạng** | Sửa từng dòng; video cũ không phải đụng | So sánh ngang khó hơn; phải bảo đảm thứ tự trường | Reviewer 2026-12-17 |

## 3. Decision
🟢 Chọn **B**. Mẫu có dòng `<!-- LAYOUT: SECTIONS` ở đầu; hồ sơ nào mang dòng đó không được có bảng, và `check_docs.py` (mục 7e) báo lỗi nếu có. Hồ sơ cũ không có dòng đó nên giữ bảng. Các ma trận so sánh (cổng theo biến thể trong `TRACKING`, phương án A và B trong `01`) được xếp theo tiêu chí, mỗi biến thể một dòng, để đọc cạnh nhau.

## 4. Consequences
- Công cụ chuyển bảng thành mục: `Docs/Documentary-System/scripts/tables_to_sections.py`.
- Mỗi shot trong `06` là một tiểu mục `### Snn` với 9 gạch đầu dòng theo thứ tự cố định (`PARSER_CONTRACT` trong mẫu); mỗi câu trong `05b §3b` là `### Tnn` với nhãn `Lời` và `Tệp`.
- Khó hơn: đổi thứ tự hay xóa một gạch đầu dòng trong shot làm lệch trường; `storyboard_html.py` in cảnh báo khi thiếu.
- Video mới của mọi ngách dùng dạng mới; video đã tạo giữ bảng cho tới khi owner yêu cầu chuyển.
