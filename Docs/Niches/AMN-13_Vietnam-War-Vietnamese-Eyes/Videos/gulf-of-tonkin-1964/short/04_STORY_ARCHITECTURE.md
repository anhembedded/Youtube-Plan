# 04 — Cấu trúc Chuyện kể (Story Architecture)

- **Video:** Gulf of Tonkin Incident 1964 (`gulf-of-tonkin-1964`)
- **Định dạng:** short (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Ngày lập:** 2026-11-18
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟡 Draft / 🟢 Pass (QG-4)

---

## 1. Bản đồ Phân đoạn Tổng thể (Sequence Map)

### 1.1 Cấu trúc Bản dài (16:9 — 3 Hồi / 5 Phân đoạn)
| Phân đoạn (Sequence) | Tên phân đoạn | Thời lượng ước tính | Mục tiêu tâm lý của phân đoạn | Điểm neo chuyển cảnh (Transition) |
| :---: | :--- | :---: | :--- | :--- |
| **Seq 1** | Mở đầu: Bối cảnh & Nghịch lý | 0:00 - 1:30 | Gợi mở tò mò, đặt câu hỏi trung tâm | Cú đẩy máy vào chủ thể + khoảng lặng |
| **Seq 2** | Thâm nhập: Lần theo dấu vết | 1:30 - 3:45 | Cung cấp dữ kiện nền, tạo cảm giác khám phá | Biến đổi nhạc nền từ trầm sang dồn dập |
| **Seq 3** | Xung đột: Mâu thuẫn bị che giấu | 3:45 - 6:30 | Đẩy kịch tính lên cao trào, phơi bày bất cập | Giọng đọc hạ xuống thì thầm |
| **Seq 4** | Cao trào: Lời giải & Sự thật | 6:30 - 8:00 | Bùng nổ nhận thức, trả lời câu hỏi trung tâm | Âm thanh vang vọng, hình ảnh mở rộng |
| **Seq 5** | Dư ba: Chiêm nghiệm thời đại | 8:00 - 9:30 | Lắng đọng cảm xúc, neo lại bài học triết lý | Fade out dần về màu đen |

### 1.2 Cấu trúc Bản ngắn (9:16 Shorts / Reels — Cấu trúc 4 Bước)
| Phân đoạn | Thời lượng | Mục tiêu giữ chân | Hành động thị giác & Kịch tính |
| :--- | :---: | :--- | :--- |
| **Hook** | 0:00 - 0:03 | Kích hoạt tò mò ngay giây đầu tiên | Chi tiết dị thường / Nghịch lý đập vào mắt |
| **Context** | 0:03 - 0:15 | Đặt khán giả vào hoàn cảnh | Manh mối bất ngờ khiến người xem không thể vuốt qua |
| **Twist** | 0:15 - 0:45 | Lật ngược tình thế / Cao trào | Lời giải đáp làm đảo lộn suy đoán ban đầu |
| **Loop / Outro** | 0:45 - 0:60 | Chốt hạ ý niệm / Vòng lặp | Câu chốt triết lý hoặc vòng lặp mượt mà về đầu video |

---

## 2. Bảng Phân tích Nhịp chi tiết (Beat Sheet)

*Quy tắc bất biến: Mỗi beat chỉ mô tả hành động, diễn biến thông tin và chức năng tâm lý; cấm viết thành câu thoại hoàn chỉnh hoặc dùng dấu ngoặc kép trích thoại (lời thoại thuộc Tầng 5).*

| Beat # | Phân đoạn | Thời lượng | Mô tả hành động / Diễn tiến thông tin | Chức năng tâm lý | Mã bằng chứng liên quan (`F-n`, `I-n`...) |
| :---: | :---: | :---: | :--- | :--- | :---: |
| B01 | Seq 1 | 0:00 - 0:20 | Xuất hiện chủ thể/sự kiện trong bối cảnh, phơi bày một chi tiết dị thường | Kích hoạt tò mò thị giác | `F-01` |
| B02 | Seq 1 | 0:20 - 0:50 | Đặt ra mâu thuẫn nhận thức: sự tương phản giữa vẻ ngoài và bản chất sự việc | Tạo nghịch lý trí tuệ | `I-01` |
| B03 | Seq 1 | 0:50 - 1:30 | Mở rộng bối cảnh thời đại và các áp lực lịch sử bao quanh | Mở rộng quy mô câu chuyện | `F-02` |
| B04 | Seq 2 | 1:30 - 2:30 | Hành trình thâm nhập và những động thái ban đầu của các bên | Xây dựng sự gắn kết cảm xúc | `F-03` |
| B05 | Seq 2 | 2:30 - 3:45 | Phát hiện những tài liệu hoặc manh mối bất thường | Khám phá chiều sâu chủ thể | `F-04`, `I-02` |
| B06 | Seq 3 | 3:45 - 5:00 | Biến cố ập đến: Áp lực gia tăng, tình thế rơi vào ngõ cụt | Đẩy vào cao trào căng thẳng | `F-05` |
| B07 | Seq 3 | 5:00 - 6:30 | Những góc khuất và các quyết định sinh tử chưa từng được phơi bày | Đồng cảm, trăn trở | `F-06`, `H-01` |
| B08 | Seq 4 | 6:30 - 7:30 | Khoảnh khắc phát lộ bằng chứng then chốt giải mã bí ẩn | Vỡ òa nhận thức | `F-07` |
| B09 | Seq 4 | 7:30 - 8:00 | Lời giải đáp trực diện cho câu hỏi kịch tính ban đầu | Thỏa mãn sự tò mò | `I-03` |
| B10 | Seq 5 | 8:00 - 9:30 | Dư âm và bài học mà câu chuyện để lại cho thời đại hôm nay | Chiêm nghiệm sâu sắc | `I-04` |

---

## 3. Rà soát Khớp nối Cổng QG-4
- [ ] Mọi beat đều có chức năng tâm lý rõ ràng, không có beat nào bị trùng lặp hoặc thừa thãi.
- [ ] 100% dữ kiện sử dụng trong các beat đều truy vết được về mã `F-n`, `I-n`, `H-n` trong Sổ bằng chứng (`02_SOURCE_DOSSIER.md`).
- [ ] Phân bổ nhịp điệu phù hợp với thời lượng mục tiêu và tinh thần của Bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`).
- [ ] Không chứa câu văn thoại kịch bản hoàn chỉnh nào.
