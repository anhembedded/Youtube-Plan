# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (Queen Trịnh Thị Ngọc Trúc) (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-7` (Hội đồng phản biện độc lập thẩm tra gói tiền kỳ trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟡 Draft <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đánh giá tổng quan:** [Các tuyên bố lịch sử có đủ bằng chứng xác thực trong Sổ bằng chứng `02` không? Có hiện tượng thổi phồng giả thuyết thành sự thật không?]
- **Điểm rủi ro & Bất định:** [Chi tiết nào còn thiếu nguồn chứng thực vững chắc; các nguồn mâu thuẫn đã được xử lý theo `[RED-01]` chưa?]
- **Kiểm tra ranh giới tâm lý `[RED-03]`:** [Có câu thoại hay trạng thái cảm xúc nào bị gán ghép tùy tiện cho nhân vật mà không có tư liệu gốc không?]

### Vai 2: Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Đánh giá tổng quan:** [Mạch chuyện có cuốn hút không? Nhịp điệu có bị trùng lặp hay lê thê ở phân đoạn nào không? Điểm bùng nổ nhận thức có thực sự giải mã câu hỏi kịch tính?]
- **Điểm rủi ro:** [Đoạn nào khiến người xem dễ chán hoặc bấm bỏ qua?]

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Đánh giá tổng quan:** [Kịch bản và Storyboard có giữ đúng tinh thần của Bản thiết kế đạo diễn (`03`) không? Có bị hiện tượng hình ảnh minh họa hời hợt cho câu chữ không? Bản đồ khoảng lặng có được tôn trọng?]
- **Điểm rủi ro:** [Những điểm sáng tạo nào có nguy cơ bị cắt gọt do áp lực kỹ thuật dựng?]

### Vai 4: Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Đánh giá tổng quan:** [Các yêu cầu về phân cảnh, hiệu ứng, âm thanh có khả thi trong công cụ dựng hiện tại không?]
- **Đề xuất kỹ thuật:** [Nếu công cụ chưa hỗ trợ hiệu ứng mong muốn, cần giải pháp thay thế nào mà vẫn giữ được tinh thần đạo diễn?]

### Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Đánh giá tổng quan:** [Có vi phạm bản quyền hình ảnh/âm thanh nào không? Có bị dính chính sách Reused Content hay Inauthentic Content không?]
- **Tình trạng phân loại tư liệu (T1–T6) `[RED-04]`:** [100% hình ảnh trong `assets/images/` đã có phân loại hợp lệ; cấm tuyệt đối ảnh AI giả dạng tư liệu (`T7`).]

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (Defect Log)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

Mọi khuyết tật phát hiện đều phải được mô tả đầy đủ theo cấu trúc 6 trường chuẩn kèm phân tích đánh đổi (Trade-off):

| Mã lỗi | Vị trí & Biến thể (Shot / Phân đoạn / Ngôn ngữ) | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | Shot 04 (0:40) [VI] | Fact Auditor | Major | Lời kể khẳng định mốc thời gian diễn ra vào năm 1964 nhưng tài liệu lưu trữ xác nhận là năm 1965 (`F-02`). Cơ chế: nhầm lẫn trong quá trình viết kịch bản lượt 2. | Làm sai lệch dữ kiện lịch sử của tập phim | Sửa mốc thời gian và thu lại câu thoại này | Tốn 3 phút cập nhật lại text kịch bản | 🟢 Đã sửa |
| `ERR-02` | Seq 3 (4:15) [Chung] | Narrative Critic | Minor | Nhạc nền dồn dập kéo dài liên tục không có điểm nghỉ. Cơ chế: thiếu khoảng lặng âm thanh theo Blueprint. | Gây mệt mỏi thính giác cho người nghe | Chèn 1.5s im lặng (giữ Room Tone -36 dB) sau câu hỏi bước ngoặt | Chỉnh lại keyframe track BGM | 🟢 Đã sửa |

---

## 3. Khuyến nghị Quay lui (Backtrack Recommendations)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
Nếu phát hiện lỗi hệ thống không thể sửa chữa cục bộ:
- [ ] Không cần quay lui (Sửa chữa trực tiếp tại Tầng 5/6).
- [ ] **Quay lui về Tầng 2 (QG-2):** Cần bổ sung nguồn tư liệu hoặc kiểm chứng lại dữ kiện khi phát hiện sự kiện thiếu bằng chứng.
- [ ] **Quay lui về Tầng 3 (QG-3):** Cần làm rõ lại tầm nhìn đạo diễn khi kịch bản đi chệch khỏi tinh thần cốt lõi.
- [ ] **Quay lui về Tầng 4 (QG-4):** Cần tái cấu trúc lại nhịp phân đoạn do vỡ mạch cảm xúc hoặc phân bổ thời lượng sai lệch.
- [ ] **Quay lui về Tầng 5 (QG-5):** Cần nén câu chữ hoặc điều chỉnh giọng đọc khi phát hiện lỗi hành văn.

---

## 4. Quyết định Cổng QG-7

<!-- REQUIRED: BOARD_VERDICT -->
- **Kết luận của Hội đồng:** [🟢 PASS — Đủ điều kiện trình Owner phê duyệt Cổng cứng HG-2]
- **Đại diện Hội đồng phản biện:** [Hội đồng phản biện độc lập]
- **Ngày ra quyết định:** [YYYY-MM-DD]

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh) để chuyển sang Quy trình 3 (Sản xuất Kỹ thuật & Thu âm).
- **Ý kiến chỉ đạo của Owner:** [Ghi nhận phê duyệt hoặc yêu cầu bổ sung]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Chữ ký Owner:** [Nathan Tran]
