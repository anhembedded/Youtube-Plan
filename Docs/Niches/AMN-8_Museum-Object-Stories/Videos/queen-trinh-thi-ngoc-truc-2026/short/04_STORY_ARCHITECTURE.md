# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (Queen Trịnh Thị Ngọc Trúc) (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-4)" -->

---

## 1. Bản đồ Phân đoạn Tổng thể (Sequence Map)

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
<!-- RULES: Long-form partitions 100% runtime into 5 standard sequences; Short-form uses 4 compressed phases. -->

### 1.1 Cấu trúc Bản dài (16:9 — 3 Hồi / 5 Phân đoạn)
| Phân đoạn (Sequence) | Tên phân đoạn | Thời lượng ước tính | Tỷ lệ thời lượng | Mục tiêu tâm lý của phân đoạn | Điểm neo chuyển cảnh (Transition) |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **`SEQ-01`** | Mở đầu: Bối cảnh & Nghịch lý | 0:00 - 1:30 | 0–15% | Kích hoạt tò mò trí tuệ, mở nghịch lý trung tâm | Cú đẩy máy cận cảnh + khoảng lặng âm thanh |
| **`SEQ-02`** | Thâm nhập: Lần theo dấu vết | 1:30 - 3:45 | 15–40% | Cung cấp dữ kiện nền, tạo cảm giác khám phá | Biến đổi nhạc nền từ trầm sang dồn dập |
| **`SEQ-03`** | Xung đột: Giằng co & Cái giá | 3:45 - 6:30 | 40–70% | Đẩy kịch tính lên cao trào, phơi bày bất cập | Giọng đọc hạ xuống thì thầm, tiếng rè radio |
| **`SEQ-04`** | Cao trào: Lời giải & Sự thật | 6:30 - 8:00 | 70–85% | Bùng nổ nhận thức, giải mã câu hỏi trung tâm | Âm thanh vang vọng, hình ảnh mở rộng |
| **`SEQ-05`** | Dư ba: Chiêm nghiệm thời đại | 8:00 - 9:30 | 85–100% | Lắng đọng cảm xúc, neo lại bài học lịch sử | Fade out dần về màu đen, cello solo |

### 1.2 Cấu trúc Bản ngắn (9:16 Shorts / Reels — Cấu trúc 4 Bước)
| Phân đoạn (Phase) | Thời lượng | Mục tiêu giữ chân | Hành động thị giác & Kịch tính | Cơ chế kỹ thuật |
| :--- | :---: | :--- | :--- | :--- |
| **`HOOK`** | 0:00 - 0:03 | Kích hoạt tò mò ngay giây đầu | Chi tiết dị thường / Nghịch lý đập vào mắt | Giọng đọc vào ngay câu hỏi chốt, cắt nhanh |
| **`CONTEXT`** | 0:03 - 0:15 | Đặt khán giả vào hoàn cảnh | Manh mối bất ngờ khiến người xem không thể vuốt | Xuất hiện tài liệu hoặc bản đồ động |
| **`TWIST`** | 0:15 - 0:45 | Lật ngược tình thế / Cao trào | Lời giải đáp làm đảo lộn suy đoán ban đầu | Cú lật tư liệu, nhịp dựng tăng tốc |
| **`LOOP_OUTRO`** | 0:45 - 0:60 | Chốt hạ ý niệm / Vòng lặp | Câu chốt triết lý hoặc vòng lặp mượt mà về đầu | Câu thoại cuối nối âm vào câu mở đầu |

---

## 2. Bảng Phân tích Nhịp chi tiết (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn), Time_Window, Action_Description, Psychological_Function, Evidence_Codes -->
<!-- RULE: Cấm viết câu văn thoại kịch bản hoàn chỉnh ở đây; chỉ mô tả hành động, dữ kiện và chức năng tâm lý. -->

| Beat # | Phân đoạn | Thời lượng | Mô tả hành động / Diễn tiến thông tin | Chức năng tâm lý | Mã bằng chứng liên quan |
| :---: | :---: | :---: | :--- | :--- | :---: |
| **`B01`** | SEQ-01 | 0:00 - 0:25 | Xuất hiện hiện vật/tư liệu trong bối cảnh, phơi bày một nghịch lý thị giác | Kích hoạt tò mò thị giác | `F-01` |
| **`B02`** | SEQ-01 | 0:25 - 0:55 | Đặt ra mâu thuẫn nhận thức: sự tương phản giữa báo cáo chính thức và thực địa | Tạo nghịch lý trí tuệ | `I-01` |
| **`B03`** | SEQ-01 | 0:55 - 1:30 | Mở rộng bối cảnh chiến dịch và áp lực lịch sử bao quanh hai bên | Mở rộng quy mô câu chuyện | `F-02` |
| **`B04`** | SEQ-02 | 1:30 - 2:30 | Lực lượng hai phía cơ động tiếp cận; triển khai đội hình tác chiến | Xây dựng sự căng thẳng ngầm | `F-03` |
| **`B05`** | SEQ-02 | 2:30 - 3:45 | Phát hiện nhật ký, báo cáo tình báo hoặc dấu vết khác thường của đối phương | Khám phá chiều sâu chủ thể | `F-04`, `I-02` |
| **`B06`** | SEQ-03 | 3:45 - 5:00 | Xung đột trực tiếp bùng nổ: Giao tranh áp sát, hỏa lực thử nghiệm gặp bế tắc | Đẩy vào cao trào căng thẳng | `F-05` |
| **`B07`** | SEQ-03 | 5:00 - 6:30 | Tình thế hiểm nghèo: Tổn thất con người gia tăng; quyết định khắc nghiệt của chỉ huy | Đồng cảm, trăn trở sâu sắc | `F-06`, `H-01` |
| **`B08`** | SEQ-04 | 6:30 - 7:30 | Khoảnh khắc phát lộ bằng chứng then chốt giải mã bí ẩn của chiến dịch | Vỡ òa nhận thức (Epiphany) | `F-07` |
| **`B09`** | SEQ-04 | 7:30 - 8:00 | Lời giải đáp trực diện cho câu hỏi kịch tính trung tâm | Thỏa mãn sự tò mò | `I-03` |
| **`B10`** | SEQ-05 | 8:00 - 9:30 | Dư âm và bài học mà câu chuyện để lại cho nhận thức lịch sử hôm nay | Chiêm nghiệm sâu sắc | `I-04` |

---

## 3. Rà soát Khớp nối Cổng QG-4 (Evaluation Matrix)

<!-- REQUIRED: EVALUATION_CHECKLIST -->
- [ ] `[QG4-CRIT-1]` Sequence Map partitions the total target runtime into narrative blocks; a shape other than the default is justified in the file.
- [ ] `[QG4-CRIT-2]` Beat Sheet defines: Beat ID, Sequence, Duration, Core Action, Psychological Function, Evidence Codes.
- [ ] `[QG4-CRIT-3]` 100% of historical facts in beats trace back to valid codes in `02_SOURCE_DOSSIER.md`.
- [ ] `[QG4-CRIT-5]` File contains zero full voice-over prose lines; structural separation preserved.
- [ ] `[QG4-CRIT-6]` At least two genuinely different structures shown with the recommended one marked, and the difference from the last two videos stated.
