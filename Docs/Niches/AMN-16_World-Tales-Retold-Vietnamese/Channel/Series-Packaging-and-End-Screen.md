# Đóng gói Series, Tập Mũi Nhọn & End Screen Chuẩn (`CH-10` · `AMN-16`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2027-01-01): Chuẩn hóa đầu/đuôi tập dài, chiến lược đăng tập mũi nhọn và End Screen tĩnh `PRO-026` cho toàn ngách `AMN-16` |
| Trạng thái | **Chính thức (Official)** — Áp dụng cho mọi series văn học / truyện kể dài của `AMN-16` (*Làm Đĩ*, *Lão Hạc*, *Chí Phèo*…) |
| Tham chiếu gốc | [Channel/README.md](README.md) (`CH-1..CH-9`) · [visual-references `BP-07`](visual-references/README.md) (bộ `5` mẫu `SCR-01..05` `v2` đã duyệt) · [PRO-026](../../../../Tasks/proposal/PRO-026.md) (ngôn ngữ chữ `FX-22` / `FX-29` thập niên 1930) · [audio-director.md](../rules/audio-director.md) · [Outro/README.md](../../../Resources/Audio/Outro/README.md) |

---

## 1. Nguyên tắc chia tập & chiến lược *Tập Mũi Nhọn*

- **Chia tập theo cảm xúc, không chia cơ học:** chủ kênh trực tiếp quyết định ranh cắt từng tập sau khi xem bản rời từng cảnh. Tiêu chí duy nhất là **đường cong cảm xúc và điểm dừng gây ức chế/tò mò đủ mạnh** — không cắt theo mốc phút tròn nếu làm đứt mạch cảm xúc.
- **Chiến lược Tập Mũi Nhọn (*Flagship / Cold-Entry Episode*):** video đăng đầu tiên của một tác phẩm có thể là **tập hay nhất, căng nhất hoặc gây ức chế nhất** — không bắt buộc phải là phần mở đầu tuyến tính. Mục tiêu của tập mũi nhọn là khiến khán giả mới **phải bấm đăng ký và tìm nghe phần còn lại ngay**.
- **Chất lượng ưu tiên hơn tiết kiệm:** không cố ép dùng bản `0` chi phí nếu một câu dẫn/hook mở đầu, câu treo cuối tập hoặc cầu nối âm nhạc mới giúp tăng rõ rệt sức hút cảm xúc. Mọi hạng mục phát sinh chi phí giọng/nhạc mới đều trình chủ kênh phê duyệt trước khi tạo.

---

## 2. Cấu trúc chuẩn một tập dài `AMN-16`

| Thứ tự | Thành phần | Thời lượng gợi ý | Quy chuẩn thẩm mỹ & âm thanh |
| :---: | :--- | :---: | :--- |
| **1** | **Cold Open / Hook** | `8–15 s` | Rơi thẳng vào xung đột đắt nhất của **chính tập đó** (hoặc lời dẫn/hook viết riêng nếu nâng chất lượng rõ rệt). **Cấm** logo intro dài `> 5 s` hoặc màn *"Ở tập trước…"* kể lể `> 30 s`. |
| **2** | **Thẻ tựa tập (`FX-29`, `style: "literary"`)** | `2.5–3.0 s` | Đúng ngôn ngữ `PRO-026`: nền đen sạch `#050505` (không 2 đường kẻ ngang letterbox, không vầng xám), **tên series / `TẬP N`** chữ `SourceSerif4-Semibold` kem ngà `#EAE1CF`, đường kẻ mảnh vàng đồng cổ `#C5A059` mờ `~45%`, **tên tập** cùng họ `SourceSerif4`; tan vào/ra êm. |
| **3** | **Bối cảnh tối giản (chỉ khi là tập giữa truyện)** | `2–6 s` | `1` dòng `FX-22` gọn hoặc `1–2` câu dẫn ngắn sắc bén giúp người xem mới nắm ngay *ai đang mắc kẹt trong chuyện gì*, không làm loãng nhịp `30 s` đầu. |
| **4** | **Thân tập (các cảnh nguyên vẹn)** | Theo nhịp cảm xúc | Giữ nguyên toàn vẹn thiết kế hình ảnh, diễn xuất giọng và `DM&E` âm thanh của từng cảnh. **Ranh nối đầu/đuôi:** cắt sạch `AMB` / `J-cut` / `BGM` của cảnh không thuộc tập đó (fade sạch `1.2–1.5 s` hoặc xuất từ stem riêng). |
| **5** | **Đoạn kết riêng (nếu là tập cuối)** | Theo tập (vd: `Epilogue 60 s`) | Giữ trọn không gian thở của câu trích/credit tác phẩm **trước** khi nối sang End Screen (tuyệt đối không đè phần tử bấm của YouTube lên câu chốt nghệ thuật). |
| **6** | **End Screen chuẩn `AMN-16` (`PRO-026`)** | **`15–20 s`** | Xem mục 3 bên dưới. |

---

## 3. Thiết kế chuẩn End Screen `AMN-16`

> **Khác biệt kênh:** `AMN-16` **chưa** có file thoại `OUTRO-nn` cố định dùng chung; **cấm** sử dụng `OUTRO-01` (thuộc `AMN-8`).

- **Mặt hình (`1920×1080`, nền đen đồng nhất `#050505`, `0` viền khung, `0` hộp màu rực):**
  - **1 câu mồi cảm xúc tĩnh ở vùng giữa-trên hoặc trên-trái (`SourceSerif4-Italic`, kem ngà `#F0ECE2`):** không nói chung chung *"Cảm ơn đã xem"*, mà **đánh thẳng vào điều người xem đang ức chế/tò mò** (vd gợi mở nghịch lý, câu hỏi chưa có đáp án).
  - **1 đường kẻ siêu mảnh vàng đồng cổ (`#C5A059`, mờ `~45%`)** giữ đúng nhận diện `PRO-026`.
  - **2 vùng trống chuẩn YouTube clickable** (bố trí thoáng, không chạm chữ):
    1. **Video tiếp theo / Tập liên quan** (dẫn thẳng sang tập kế hoặc tập mũi nhọn kế tiếp).
    2. **Nút Đăng ký kênh** hoặc **Danh sách phát trọn bộ tác phẩm**.
- **Mặt âm thanh:**
  - Kéo êm đuôi nhạc/không khí của cảnh cuối xuyên suốt `15–20 s` rồi fade-out sạch ở `2–3 s` cuối (tuyệt đối không tắt lặng đột ngột trước khi End Screen kịp hiện).
  - Khi chủ kênh muốn có **giọng kết gọi đăng ký/mời xem tiếp**, thu riêng `1–2` câu đúng tông văn học điềm tĩnh (không hô hào quảng cáo) trên nền nhạc hạ nhẹ `−10…−12 dB`.
- **An toàn chuẩn phát hành:** giữ mức âm lượng toàn tập `−14.0 LUFS`, True Peak `≤ −1.0 dBTP` trên file giao (`true_peak_db: -1.8` tại WAV limiter).

---

## 4. Quy chuẩn đóng gói xuất bản mỗi tập

- **Tiêu đề:** vừa kéo người mới chưa biết truyện (gợi xung đột / câu hỏi), vừa định danh rõ tác phẩm và vị trí tập (vd: `[Tên truyện] — [Câu/tên tập gợi tò mò] | Vũ Trọng Phụng`). Nếu đăng tập mũi nhọn trước, tránh đánh số kiểu *"Tập 4"* trần trụi làm người lạ ngại bấm — ưu tiên đặt tựa đứng độc lập và ghi rõ vị trí trong mô tả/playlist.
- **Thumbnail:** thống nhất bảng màu sơn dầu trầm Đông Dương (`BP-06`), lấy **vật chứng hoặc ánh mắt căng thẳng** làm tâm điểm; nhãn tập nhỏ thanh lịch (nếu có); tránh hình thể gợi tình để giữ phân phối sạch.
- **Danh sách phát & điều hướng:** gom mọi tập cùng tác phẩm vào `1` Playlist; `3` dòng đầu mô tả và bình luận ghim luôn dẫn link **Tập mũi nhọn / Tập tiếp theo / Trọn bộ Playlist**, kèm **chapters** theo cảnh và ngữ cảnh văn học tác phẩm.
- **Phụ đề:** kiểm tra rút gọn dòng dài cho dễ đọc trên điện thoại; không để chữ che mặt hoặc vùng nút bấm của YouTube.
