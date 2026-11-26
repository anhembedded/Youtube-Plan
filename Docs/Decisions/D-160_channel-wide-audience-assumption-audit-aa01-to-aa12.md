# D-160 — Áp dụng Kiểm toán Giả định Khán giả (`AA-01`..`AA-12`) dùng chung toàn dự án trước cổng `QG-5`

- **Ngày quyết định:** 2026-11-26
- **Trạng thái:** Accepted
- **Người quyết định:** The owner (`Nathan Tran` — trong chat: *"Ê bạn, update cái này vào quy trình cho tui đi ... đánh giá xem nó sẽ nằm ở đâu"*)
- **Phạm vi:** Toàn dự án (`Docs/Documentary-System/common/`) và mọi ngách đang dùng quy trình 3×8 (`AMN-8`, `AMN-13`, `AMN-14`...); không sửa hoặc phình bảng `AX-1`..`AX-12` riêng của ngách `AMN-8`.

---

## 1. Bối cảnh & Đánh giá Vị trí trong Kiến trúc

Phản biện kịch bản đầu tiên dưới góc nhìn người xem lần đầu cho thấy một lỗ hổng hệ thống mà các bảng kiểm cũ chưa tách bạch: một kịch bản có thể **đạt 100% chuẩn độ dài câu và bằng chứng**, đạt các nguyên tắc trải nghiệm `AX-1`..`AX-12` trên giấy, nhưng vẫn **ngầm mặc định khán giả có sẵn kiến thức nền** về địa lý, triều đại, thuật ngữ nghệ thuật, chuỗi nhân quả hoặc quy ước văn hóa.

Đánh giá kiến trúc `Docs/Documentary-System/` ([D-141](D-141_three-process-8-layer-documentary-system.md)):
1. **Đặt ở cấp hệ thống chung (`Docs/Documentary-System/common/`) thay vì gộp vào `AMN-8/Channel/`:** Bộ 12 tiêu chí `AA-01`..`AA-12` kiểm tra mức độ giả định kiến thức ở bất kỳ chủ đề nào (lịch sử, bảo tàng, quân sự, kỹ thuật), nên thuộc lớp quy trình chung (`One source of truth`: định nghĩa một lần tại [`GUIDE_VOICEOVER_WRITING.md §2b`](../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md)), giữ nguyên bảng `AX-1`..`AX-12` gọn sạch cho bản sắc trải nghiệm riêng của `AMN-8`.
2. **Tách `4` tầng kiểm tra độc lập:**
   - **Audience Assumption Audit (`AA-01`..`AA-12` — cấp dự án):** Kịch bản có đang mặc định người nghe biết/hiểu điều video chưa nói không?
   - **Audience Experience (`AX-n` — cấp từng ngách):** Sau khi xem, khán giả có được định hướng, giữ nhịp và thỏa mãn đúng bản sắc ngách không?
   - **Retention Review (`WORKFLOW_05`/`07` Format Profile):** Hook, re-hook, mật độ thông tin và sức giữ chân.
   - **Editorial Review (`WORKFLOW_01`/`07`):** Mạch luận điểm, bằng chứng `F/I/H/U` và ranh giới không bịa đặt.
3. **Điểm nối Tầng 5 ↔ Tầng 6–7 (`AA-07` Visual Literacy):** Các mã `AA-01`..`AA-06`, `AA-08`..`AA-12` được kiểm đủ ngay tại Tầng 5 trước cổng `QG-5` (`[QG5-CRIT-10]`); riêng **`AA-07`** tại Tầng 5 kiểm phần đòi hỏi từ cột *Visual Cue*, và chỉ được chốt hoàn chỉnh trên ảnh/đồ họa thật tại Tầng 6 (`QG-6`) và Tầng 7 (`QG-7`).

---

## 2. Quyết định

1. Thiết lập [`GUIDE_VOICEOVER_WRITING.md §2b`](../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md) làm **nguồn quy định duy nhất (Single Source of Truth)** cho bộ **`AA-01`..`AA-12`**, quy tắc *"Do not assume the audience has prior knowledge unless the script explicitly establishes it"*, ba mức độ (`High` / `Medium` / `Low`, không chấm PASS/FAIL máy móc mà chỉ rõ Beat/Câu) và ranh giới chống biến video thành bài giảng nhập môn.
2. Cập nhật [`WORKFLOW_05_SCRIPTWRITING.md`](../Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md) (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`, Bước `3b`, tiêu chuẩn `[QG5-CRIT-10]`) và [`05_SCRIPT.template.md`](../Documentary-System/common/artifact-templates/05_SCRIPT.template.md) (Mục `2b`).
3. Cập nhật [`WORKFLOW_07_EDITORIAL_REVIEW.md`](../Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_07_EDITORIAL_REVIEW.md) & [`07_REVIEW_REPORT.template.md`](../Documentary-System/common/artifact-templates/07_REVIEW_REPORT.template.md) để Vai 2 phúc kiểm độc lập kết quả `AA-01`..`AA-12` (bao gồm đối chiếu `AA-07` trên khung hình `preview/` thật) tách bạch với `AX` / Retention / Editorial.
4. Trỏ đồng bộ từ các kỹ năng `.agents/skills/write-script/`, `edit-narration/`, `review-preproduction/` và hồ sơ `AMN-8/Channel/Editorial-and-Trust.md` §5 (`CH-10`) về nguồn chuẩn mà không sao chép lại bảng tiêu chí.
