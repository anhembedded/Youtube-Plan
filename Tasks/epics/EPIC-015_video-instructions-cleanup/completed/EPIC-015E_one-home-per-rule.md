# EPIC-015E — Mỗi quy tắc một chỗ: gỡ sáu quy tắc bị chép lặp, để link về nơi gốc

**Status:** 🟢 Done
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); phát hiện trùng lặp quy tắc ở buổi rà soát cùng ngày
**Risk:** 🟡 — Cắt tỉa văn bản lặp lại trên nhiều file, cần đảm bảo không làm mất thông tin gốc
**Size:** M — rà soát và tinh giản trên 5 tài liệu hướng dẫn và quy tắc
**Epic:** [EPIC-015](../README.md)
**Depends on:** EPIC-015D

## Resume
- Last verified result: Đã quy hoạch 6 nhóm quy tắc về đúng nơi sở hữu duy nhất; thay thế các đoạn sao chép rải rác bằng liên kết ngắn gọn; các tiêu chí AC1-6 hoàn thành; check_docs.py và status_page.py xanh.
- Unchecked criteria: Không còn.
- Blocker: Không có.
- Next action: Hoàn thành, chuyển task sang completed.

---

## 1. Context and problem

### 1.1 Context
- Buổi rà soát ngày 2026-11-16 phát hiện 6 nhóm quy tắc đang bị sao chép nguyên văn hoặc tóm tắt lặp lại ở 3 đến 5 nơi khác nhau:
  1. *Lưỡi dao biên tập (1 ý / ~40 từ, không kết giả trước 80%):* chép ở `produce-video` mục 3, `edit-narration` mục 3, `documentary-script-review` mục 3, `Video-Workflow.md` §2c. Nơi gốc chuẩn là `CH-7`.
  2. *Năm dấu hiệu tin cậy & nhãn AI:* chép ở `produce-video` 8a, `Video-Workflow.md` §2a, `review-video` rubric. Nơi gốc chuẩn là `CH-9`.
  3. *Kiểm hai lăng kính (phiên riêng, tối đa 2 vòng, CS-008):* chép ở `produce-video` 4, `documentary-script-review`, `adapt-video-vietnamese` 5, `Video-Workflow.md`, `document-rules.md` 7b. Nơi gốc chuẩn là `documentary-script-review`.
  4. *Cổng Storyboard tĩnh (D-119):* chép ở `produce-video`, `use-vidkit`, `Video-Workflow.md`. Nơi gốc chuẩn là `use-vidkit`.
  5. *Sa bàn động FX-18 (D-115):* chép ở `produce-video` và `use-vidkit`. Nơi gốc chuẩn là `use-vidkit`.
  6. *Quy trình rà soát `check_narration.py`:* chép ở `produce-video`, `adapt-video-vietnamese`, `edit-narration`, `documentary-script-review`. Nơi gốc chuẩn là `edit-narration`.
- Khi có một quyết định mới làm thay đổi quy tắc (như D-121 đổi kiểu chữ, cấm thẻ), người cập nhật chỉ sửa ở 1 file mà quên 4 file còn lại, dẫn đến tình trạng mâu thuẫn (như trường hợp M1 với `FX-09`).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Vi phạm nguyên tắc cốt lõi Một nguồn sự thật (Single Source of Truth) | Sao chép văn bản thay vì dẫn liên kết | Toàn bộ hệ thống rule |
| PRB-2 | Nguy cơ phân kỳ quy tắc (drift) khi có quyết định sửa đổi | Các bản sao chép không được cập nhật đồng thời | Thực thi sản xuất video |
| PRB-3 | Lãng phí token khi nạp nhiều tài liệu có nội dung trùng lắp | Các đoạn văn bản dài hàng trăm chữ lặp lại vô ích | Chi phí context của LLM |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Mỗi nhóm quy tắc chỉ có đúng 1 nơi định nghĩa chi tiết duy nhất | Rà soát 6 nhóm quy tắc, chỉ 1 file giữ nội dung gốc | PRB-1 |
| CR-2 | Các nơi khác chỉ giữ liên kết và tóm tắt không quá 1 dòng | Các file phụ chỉ trỏ Markdown link về file gốc | PRB-2, PRB-3 |

## 3. Acceptance criteria
- [x] 1. Khóa `CH-7` là nơi duy nhất giữ định nghĩa Lưỡi dao biên tập và ngân sách 40 từ; các tài liệu khác chỉ trích dẫn liên kết (CR-1).
- [x] 2. Khóa `CH-9` là nơi duy nhất giữ chi tiết 5 dấu hiệu tin cậy; `produce-video` bước 8a rút gọn thành link trỏ tới `CH-9` của ngách (CR-1).
- [x] 3. Khóa `.agents/skills/documentary-script-review/SKILL.md` là nơi duy nhất giữ quy trình kiểm độc lập hai lăng kính; `produce-video` bước 4 và `document-rules.md` chỉ dẫn link và các điều kiện kích hoạt (CR-1).
- [x] 4. Khóa `.agents/skills/use-vidkit/SKILL.md` là nơi duy nhất giữ chi tiết kỹ thuật Cổng Storyboard (D-119) và Sa bàn động FX-18 (D-115) (CR-1).
- [x] 5. Khóa `.agents/skills/edit-narration/SKILL.md` là nơi duy nhất mô tả cách chạy và giải nghĩa kết quả của `check_narration.py` (CR-1).
- [x] 6. Chạy `python3 .github/scripts/check_docs.py` đạt kết quả xanh, không gãy liên kết nội bộ.

## 4. Approach
- Xác định rõ bảng phân vai "Ai sở hữu quy tắc nào" (Canonical Ownership Table).
- Tại các file vệ tinh, thay thế đoạn văn bản dài bằng một câu mệnh lệnh ngắn gọn kèm liên kết.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/produce-video/SKILL.md` | Thay thế các đoạn sao chép bằng liên kết |
| `.agents/skills/adapt-video-vietnamese/SKILL.md` | Thay thế các đoạn sao chép bằng liên kết |
| `.agents/skills/documentary-script-review/SKILL.md` | Tinh gọn các đoạn lặp lại, dẫn link về `CH-7` và `edit-narration` |
| `.agents/skills/use-vidkit/SKILL.md` | Giữ vai trò chủ thể duy nhất định nghĩa chi tiết D-115 và D-119 |
| `.agents/rules/document-rules.md` | Dẫn liên kết quy trình kiểm hai lăng kính về `documentary-script-review` |

## 6. Verification
- Rà soát các vị trí đã cập nhật liên kết.
- `check_docs.py` và `status_page.py` chạy qua xanh.

## Notes (written when done)
Hoàn thành quy hoạch 6 nhóm quy tắc về nơi định nghĩa gốc duy nhất, loại bỏ tình trạng chép lặp và phân kỳ quy tắc trong toàn bộ hệ thống tài liệu hướng dẫn.
