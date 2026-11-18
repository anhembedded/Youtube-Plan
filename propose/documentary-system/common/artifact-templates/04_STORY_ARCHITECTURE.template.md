# 04 — Cấu trúc Chuyện kể (Story Architecture)

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}}
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟡 Draft / 🟢 Pass (QG-4)

---

## 1. Bản đồ Phân đoạn Tổng thể (Sequence Map)

*Dành cho bản dài (16:9): Cấu trúc 3 hồi / 5 phân đoạn lớn.*
*Dành cho bản ngắn (9:16): Cấu trúc Hook (0-3s) $\rightarrow$ Context (3-15s) $\rightarrow$ Twist (15-45s) $\rightarrow$ Loop/Resolution (45-60s).*

| Phân đoạn (Sequence) | Tên phân đoạn | Thời lượng ước tính | Mục tiêu tâm lý của phân đoạn | Điểm neo chuyển cảnh (Transition) |
| :---: | :--- | :---: | :--- | :--- |
| **Seq 1** | Mở đầu: Bối cảnh & Nghịch lý | 0:00 - 1:30 | Gợi mở tò mò, đặt câu hỏi trung tâm | Cú đẩy máy vào chủ thể + khoảng lặng |
| **Seq 2** | Thâm nhập: Lần theo dấu vết | 1:30 - 3:45 | Cung cấp dữ kiện nền, tạo cảm giác khám phá | Biến đổi nhạc nền từ trầm sang dồn dập |
| **Seq 3** | Xung đột: Mâu thuẫn bị che giấu | 3:45 - 6:30 | Đẩy kịch tính lên cao trào, phơi bày bất cập | Giọng đọc hạ xuống thì thầm |
| **Seq 4** | Cao trào: Lời giải & Sự thật | 6:30 - 8:00 | Bùng nổ nhận thức, trả lời câu hỏi trung tâm | Âm thanh vang vọng, hình ảnh mở rộng |
| **Seq 5** | Dư ba: Chiêm nghiệm thời đại | 8:00 - 9:30 | Lắng đọng cảm xúc, neo lại bài học triết lý | Fade out dần về màu đen |

---

## 2. Bảng Phân tích Nhịp chi tiết (Beat Sheet)

Mỗi Beat đại diện cho một bước chuyển động cảm xúc hoặc một đơn vị thông tin hoàn chỉnh:

| Beat # | Phân đoạn | Thời lượng | Mô tả hành động / Diễn tiến thông tin | Chức năng tâm lý (Tò mò / Căng thẳng / Vỡ òa...) | Mã bằng chứng liên quan (`F-n`, `I-n`...) |
| :---: | :---: | :---: | :--- | :--- | :---: |
| B01 | Seq 1 | 0:00 - 0:20 | Xuất hiện chủ thể/sự kiện trong bối cảnh, một chi tiết dị thường | Kích hoạt tò mò thị giác | `F-01` |
| B02 | Seq 1 | 0:20 - 0:50 | Đặt ra câu hỏi cốt lõi: Tại sao sự việc này lại diễn ra như vậy? | Tạo nghịch lý trí tuệ | `I-01` |
| B03 | Seq 1 | 0:50 - 1:30 | Giới thiệu bối cảnh thời đại đầy biến động | Mở rộng quy mô câu chuyện | `F-02` |
| B04 | Seq 2 | 1:30 - 2:30 | Hành trình thâm nhập hoặc cuộc đời nhân vật liên quan | Xây dựng sự gắn kết cảm xúc | `F-03` |
| B05 | Seq 2 | 2:30 - 3:45 | Những manh mối hoặc tư liệu mang tính bước ngoặt | Khám phá chiều sâu chủ thể | `F-04`, `I-02` |
| B06 | Seq 3 | 3:45 - 5:00 | Biến cố ập đến: Xung đột, áp lực, tình thế hiểm nghèo | Đẩy vào cao trào căng thẳng | `F-05` |
| B07 | Seq 3 | 5:00 - 6:30 | Những diễn biến chìm nổi, những góc khuất chưa kể | Đồng cảm, trăn trở | `F-06`, `H-01` |
| B08 | Seq 4 | 6:30 - 7:30 | Khoảnh khắc phát lộ hoặc giải mã bí ẩn | Vỡ òa nhận thức | `F-07` |
| B09 | Seq 4 | 7:30 - 8:00 | Lời giải đáp trực diện cho nghịch lý ban đầu | Thỏa mãn sự tò mò | `I-03` |
| B10 | Seq 5 | 8:00 - 9:30 | Di sản hoặc dư âm câu chuyện để lại cho hôm nay | Chiêm nghiệm sâu sắc | `I-04` |

---

## 3. Rà soát Khớp nối Cổng QG-4
- [ ] Mọi beat đều có chức năng tâm lý rõ ràng, không có beat nào bị thừa thãi hoặc nói chuyện vu vơ.
- [ ] 100% dữ kiện sử dụng trong các beat đều truy vết được về mã `F-n`, `I-n`, `H-n` trong Sổ bằng chứng (`02_SOURCE_DOSSIER.md`).
- [ ] Phân bổ nhịp điệu phù hợp với thời lượng mục tiêu và tinh thần của Bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`).
