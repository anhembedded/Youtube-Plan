# D-233 — Chuẩn hệ thống Audience-First Packaging (Từ Nhu cầu Khán giả đến Đo kiểm Bề mặt)

- **Trạng thái:** Accepted (Chấp thuận theo chỉ thị nâng cấp toàn hệ thống của Owner ngày 2026-12-16)
- **Ngày quyết định:** 2026-12-16
- **Người duyệt:** Owner (`Nathan Tran`)
- **Phạm vi:** Toàn dự án (`Docs/Documentary-System/`, `.agents/skills/`, `Validation-Strategy.md`, mẫu ngách và các ngách đang chạy; kế thừa và mở rộng nguyên tắc của [D-229](D-229_amn15-learner-centric-packaging.md) cho mọi ngách mà không đồng phục hóa giọng riêng từng kênh)
- **Căn cứ:** [O2](../Project-Management/Initiation-phase/Clarify/Clarify.md), [AC3](../Project-Management/Initiation-phase/Clarify/Clarify.md), [C1](../Project-Management/Initiation-phase/Clarify/Clarify.md), [C5](../Project-Management/Initiation-phase/Clarify/Clarify.md), [D-141](D-141_three-process-8-layer-documentary-system.md), [D-161](D-161_layer1-editorial-direction-upgrade-and-system-sync.md), [D-229](D-229_amn15-learner-centric-packaging.md)

---

## 1. Vấn đề cần giải quyết

Quy trình đóng gói trước đây dễ bắt đầu từ góc nhìn người làm nội dung (*"Video này nói về chủ đề gì?"* rồi lấy luôn tên tập nội bộ làm tiêu đề công khai), dẫn đến 4 điểm nghẽn:
1. Nhầm **tiêu đề ngắn / đủ ký tự** với **lý do khán giả bấm xem**.
2. Gộp chung các bề mặt khám phá khác nhau (`Search`, `Browse / Suggested`, `Shorts / Reels Feed`).
3. Thổi phồng phạm vi hoặc công nghệ ngoài bằng chứng (như `"Every"`, `"NO AI"`, `"real footage"` khi chưa thật sự đúng).
4. Đọc số liệu sau đăng chung chung, dễ gộp thay đổi tiêu đề tuần tự thành *"thử nghiệm A/B"*.

---

## 2. Quyết định

Thiết lập nguyên tắc vận hành xuyên suốt 8 tầng (không tạo thêm tầng mới hay nhân đôi tài liệu cổng):

> **Lý do khán giả muốn xem đi trước phần mô tả chủ đề của người làm phim.**

1. **Tầng 1 (`WORKFLOW_01` & `01_EDITORIAL_DIRECTION.md`):** Khai báo rõ **Bề mặt chính / phụ** (`Search`, `Browse / Suggested`, `Shorts / Reels Feed`), **Ý định & nhu cầu khán giả** (họ muốn hiểu, giải quyết hoặc trải nghiệm điều gì, kèm câu hỏi tự nhiên bằng ngôn ngữ mục tiêu), **Payoff kỳ vọng**, và tách bạch **Bằng chứng truy vấn / thị trường thật** với **`EDITORIAL HYPOTHESIS / UNMEASURED`**.
2. **Tầng 3–7 (`WORKFLOW_03`, `WORKFLOW_05`, `WORKFLOW_07`):** Bảo vệ **Cầu nối Lời hứa ↔ Giá trị thực (`Promise–Payoff Alignment`)**; kiểm 7 điểm Audience-First (`Intent`, `Value`, `Promise–Payoff`, `Surface Fit`, `Packaging Pair`, `Trust`, `Testability`) theo `PASS / REVISE / FAIL` (không chấm điểm giả); cấm mở rộng phạm vi khi chưa quay lui cổng.
3. **Tầng 8 & Xuất bản (`WORKFLOW_08`, `Publish-Pack.md`, `packaging-and-hooks.md`, `checklist.md`, `prepublish.py`):**
   - Không mặc định dùng tên tập nội bộ hay slug làm tiêu đề công khai.
   - Đưa ra 2–3 hướng tiêu đề + ảnh bìa/khung mở **khác góc hứa thật sự** (không chỉ đảo trật tự từ), vận hành theo cặp lời hứa.
   - Mở đầu mô tả theo **lợi ích cho người xem** trước mục nguồn và minh bạch; bình luận ghim mở câu chuyện tự nhiên với khán giả thay vì dán thô sổ nguồn nội bộ.
   - Cấm hứa quá sự thật (`"Every"`, `"All"`, `"NO AI"`, `"real footage"` khi không đúng toàn bộ).
4. **Sau xuất bản (`Results.md`, `Channel-Results.md`, `read-channel-results`, `Validation-Strategy.md`):** Đọc tách riêng theo từng bề mặt (`Search`, `Browse / Suggested`, `Shorts / Reels Feed`, chuyển tiếp phễu), ghi `PENDING` khi thiếu mẫu, và **không gọi việc đổi tiêu đề tuần tự là thử nghiệm A/B ngẫu nhiên**.

---

## 3. Chính sách Chuyển đổi & Tôn trọng Bản sắc Ngách

- Áp dụng **Migration Policy** ([QUALITY_GATES_QG0_TO_QG8.md](../Documentary-System/common/gates/QUALITY_GATES_QG0_TO_QG8.md#12-cơ-chế-quay-lui-backtrack-matrix--quy-tắc-hủy-hiệu-lực-reset-rule)): **không** cập nhật hàng loạt hay hủy hiệu lực các tập đã khóa `HG-1..3` hoặc đã xuất bản; áp dụng chuẩn mới cho đề tài mới, biến thể chưa khóa, hoặc đề xuất thử nghiệm được Owner duyệt rõ tại `HG-3`.
- Giữ toàn quyền tự do phong cách theo từng ngách: `AMN-13` giữ chuẩn sử liệu – không giật gân – `Curiosity` có kiểm chứng; `AMN-15` giữ chuẩn storytelling giải trí kết hợp học A2–B1 theo [D-229](D-229_amn15-learner-centric-packaging.md) (không ép mọi video thành công thức `"How to"`).
