# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}}
- **Cổng chất lượng:** `QG-7`
- **Kết luận:** 🟡 REVISE / 🟢 PASS / 🔴 BLOCKED

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập

### Vai 1: Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor)
- **Đánh giá tổng quan:** [Các tuyên bố lịch sử có đủ bằng chứng xác thực không? Có sự suy diễn tùy tiện nào không?]
- **Điểm rủi ro:** [Chi tiết nào còn thiếu nguồn chứng thực vững chắc?]

### Vai 2: Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic)
- **Đánh giá tổng quan:** [Mạch chuyện có cuốn hút không? Nhịp điệu có bị trùng lặp hay lê thê ở đoạn nào không?]
- **Điểm rủi ro:** [Đoạn nào khiến người xem dễ chán hoặc bấm bỏ qua?]

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian)
- **Đánh giá tổng quan:** [Bản dựng/kịch bản có giữ đúng tinh thần của Bản thiết kế đạo diễn (`03`) không? Có bị hiện tượng hình ảnh minh họa hời hợt cho câu chữ không?]
- **Điểm rủi ro:** [Những điểm sáng tạo nào có nguy cơ bị cắt gọt do áp lực kỹ thuật?]

### Vai 4: Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability)
- **Đánh giá tổng quan:** [Các yêu cầu về phân cảnh, hiệu ứng, âm thanh có khả thi trong công cụ dựng hiện tại không?]
- **Đề xuất kỹ thuật:** [Nếu công cụ chưa hỗ trợ hiệu ứng mong muốn, cần giải pháp thay thế nào mà vẫn giữ được tinh thần đạo diễn?]

### Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright)
- **Đánh giá tổng quan:** [Có vi phạm bản quyền hình ảnh/âm thanh nào không? Có bị dính chính sách Reused Content hay Inauthentic Content không?]
- **Tình trạng giấy phép:** [100% hình ảnh trong `assets/images/` đã có giấy phép hợp lệ chưa?]

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (Defect Log)

Mọi khuyết tật phát hiện đều phải được mô tả đầy đủ theo cấu trúc 6 trường chuẩn kèm phân tích đánh đổi (Trade-off):

| Mã lỗi | Vị trí (Shot / Beat / Đoạn) | Vai phản biện | Mức độ (Critical / Major / Minor) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | Shot 04 (0:40) | Fact Auditor | Major | Lời kể khẳng định sự kiện diễn ra vào năm 1962 nhưng tài liệu lưu trữ xác nhận là 1964 (`F-02`). Cơ chế: nhầm lẫn trong quá trình viết kịch bản lượt 2. | Làm sai lệch dữ kiện lịch sử của tập phim | Sửa mốc thời gian thành 1964 và thu lại câu thoại này | Tốn 3 phút render lại câu thoại | 🟢 Đã sửa |
| `ERR-02` | Seq 3 (4:15) | Narrative Critic | Minor | Nhạc nền dồn dập kéo dài quá 1 phút không có điểm nghỉ. Cơ chế: thiếu khoảng lặng âm thanh. | Gây mệt mỏi thính giác cho người nghe | Chèn 1.5s im lặng hoàn toàn sau câu hỏi lật ngược tình thế | Phải chỉnh lại keyframe của track BGM | 🟢 Đã sửa |

---

## 3. Khuyến nghị Quay lui (Backtrack Recommendations)

Nếu phát hiện lỗi hệ thống không thể sửa chữa cục bộ:
- [ ] Không cần quay lui (Sửa chữa trực tiếp tại Tầng 6/7).
- [ ] **Quay lui về Tầng 2 (QG-2):** Cần bổ sung nguồn tư liệu hoặc kiểm chứng lại dữ kiện lịch sử.
- [ ] **Quay lui về Tầng 4 (QG-4):** Cần tái cấu trúc lại nhịp phân đoạn do vỡ mạch cảm xúc.
- [ ] **Quay lui về Tầng 3 (QG-3):** Cần làm rõ lại tầm nhìn đạo diễn.

---

## 4. Quyết định Cổng QG-7
- **Kết luận:** [🟢 PASS — Đủ điều kiện chuyển sang dựng hoàn chỉnh & Tầng 8]
- **Người ký duyệt báo cáo:** [Hội đồng phản biện]
