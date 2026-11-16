# EPIC-015F — Nâng cấp `Video-Workflow.md` AMN-8 lên bản 3.0 và chuẩn hóa phần khai báo của từng ngách

**Status:** 🟢 Done
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); phát hiện tài liệu quy trình bị cũ ở buổi rà soát cùng ngày
**Risk:** 🟢 — `Video-Workflow.md` bản 3.0 đã được owner phê duyệt chính thức (D-129)
**Size:** M — viết lại quy trình AMN-8, tách khung khai báo mẫu cho các ngách khác
**Epic:** [EPIC-015](../README.md)
**Depends on:** EPIC-015E, EPIC-015G

## Resume
- Last verified result: Owner đã chính thức phê duyệt `Video-Workflow.md` bản 3.0 cho AMN-8 và quyết định [D-129](../../../../Docs/Decisions/D-129_amn8-video-workflow-3-and-batch-touchpoints.md) đã được ghi nhận; `check_docs.py` xanh 100%.
- Unchecked criteria: None.
- Blocker: None.
- Next action: None.

---

## 1. Context and problem

### 1.1 Context
- `Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md` hiện dừng ở bản 2.2 (ngày 2026-11-11).
- Trong vòng 5 ngày qua, đã có hàng loạt quyết định quan trọng của owner làm thay đổi thực tế sản xuất của AMN-8 nhưng chưa được cập nhật vào quy trình:
  - [D-104](../../../../Docs/Decisions/D-104_amn8-one-long-video-southern-tour-16x9.md): Sản xuất video dài 16:9.
  - [D-107](../../../../Docs/Decisions/D-107_amn8-southern-tour-owner-voice-text.md): Viết lời tiếng Việt trước theo câu chữ của owner.
  - [D-114](../../../../Docs/Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md): Chuẩn thời lượng (Shorts ~2 phút, Long 8–15 phút).
  - [D-117](../../../../Docs/Decisions/D-117_amn8-southern-tour-background-music-required.md): Bắt buộc có nhạc nền và cấu trúc đoạn kết.
  - [D-118](../../../../Docs/Decisions/D-118_amn8-literary-voice-central-idea.md): Giọng văn chương và ý tưởng triết học trung tâm.
  - [D-119](../../../../Docs/Decisions/D-119_vidkit-storyboard-preview-gate-before-full-render.md): Cổng duyệt Storyboard tĩnh trước khi thu giọng.
  - [D-121](../../../../Docs/Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md): Chữ trơn nhỏ không hộp.
- Ngoài ra, cấu trúc tài liệu bị lỗi hình thức: các mục bị đánh số lộn xộn (2, 2c, 2b, 2a); toàn bộ lịch sử 12 lần sửa đổi bị nhồi nhét vào 1 ô bảng duy nhất làm vỡ bố cục.
- Ngách AMN-13 hiện chưa có file `Workflow/Video-Workflow.md` riêng nên các trợ lý làm việc trên AMN-13 thường phải đọc chéo tài liệu của AMN-8.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tài liệu quy trình chính thức bị tụt hậu so với các quyết định mới nhất | Chưa thực hiện việc tổng hợp quy trình sau đợt ra quyết định D-104..D-123 | Đội ngũ sản xuất, tính pháp lý của quy trình |
| PRB-2 | Lỗi cấu trúc mục và ô bảng quá dài gây khó đọc | Trình bày không tuân thủ quy tắc tài liệu | Tính rõ ràng của tài liệu |
| PRB-3 | Ngách AMN-13 thiếu quy trình chuẩn hóa riêng | Chưa có mẫu quy trình chuẩn cấp ngách | Quy trình sản xuất AMN-13 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Bản 3.0 phản ánh đầy đủ các quyết định từ D-104 đến D-123 | Bảng đối chiếu quyết định trong tài liệu | PRB-1 |
| CR-2 | Thứ tự các đề mục hợp lý, lịch sử phiên bản tách bạch | Đánh số 1, 2, 3... rõ ràng, không gộp lịch sử vào 1 ô | PRB-2 |
| CR-3 | Có mẫu khung quy trình áp dụng được cho AMN-13 | Tạo khung mẫu hoặc hướng dẫn lập workflow cho ngách mới | PRB-3 |

## 3. Acceptance criteria
- [x] 1. Soạn thảo dự thảo `Video-Workflow.md` bản 3.0 cho AMN-8: tích hợp video dài (D-104, D-114), nhạc nền (D-117), văn phong văn học (D-118), Cổng Storyboard (D-119), chữ trơn không hộp (D-121), ranh giới bản đồ (D-126), quy tắc 5 điểm quy trình (D-127) (CR-1).
- [x] 2. Sắp xếp lại cấu trúc các mục logic: Bắt đầu -> Kịch bản & Nghiên cứu -> Thị giác & Storyboard -> Giọng & Âm thanh -> Dựng & Kiểm tra -> Xuất bản (CR-2).
- [x] 3. Tách lịch sử phiên bản thành bảng riêng ở cuối tài liệu, tuân thủ giới hạn hiển thị bảng (CR-2).
- [x] 4. Tạo mẫu quy trình ngách tại `.agents/templates/workflow.md` để AMN-13 và các ngách tương lai tái sử dụng (CR-3).
- [x] 5. Trình owner phê duyệt bản 3.0 và ghi nhận quyết định phê duyệt ([D-129](../../../../Docs/Decisions/D-129_amn8-video-workflow-3-and-batch-touchpoints.md)).

## 4. Approach
- Giữ nguyên các giá trị cốt lõi đã được kiểm chứng (Insight, Lưỡi dao biên tập, 5 dấu hiệu tin cậy).
- Cập nhật các khâu sản xuất hiện đại với `vidkit` làm trung tâm.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md` | Nâng cấp toàn diện lên bản 3.0 |
| `.agents/templates/workflow.md` | Tạo mẫu khung quy trình cho các ngách |

## 6. Verification
Kiểm tra tính đầy đủ của các quyết định được dẫn chứng; chạy `check_docs.py` xanh. Chưa làm: AC5 (chờ owner phê duyệt).

## Notes (written when done)
