# Tầng 0 — Quy chuẩn Phong cách Thị giác & Âm thanh (Niche Style Guide)

- **Mã ngách:** `AMN-8`
- **Tên ngách:** Objects of Asia (`museum-object-stories`)
- **Ngày ban hành:** 2026-11-18 (Cập nhật chuẩn hóa theo [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md))
- **Hồ sơ gốc:** [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md), [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [`../Channel/Visual-Effects-Checklist.md`](../Channel/Visual-Effects-Checklist.md), [`../Channel/BGM/README.md`](../Channel/BGM/README.md), [`../Channel/SFX/README.md`](../Channel/SFX/README.md)

---

## 1. Bản sắc Thị giác (Visual Identity)

### Bảng màu Chủ đạo & Phong cách Cổ vật (Museum Elegance)
- **Màu nền chủ đạo:** Nền tối bảo tàng `#111215` hoặc xám thẫm `#1A1B1E` để làm nổi bật bề mặt hiện vật.
- **Màu nhấn thương hiệu:** Vàng đồng cổ `#C5A059` hoặc hổ phách `#D4AF37`.
- **Màu chữ chính:** Trắng ngà dịu `#EDEDED` (tương phản cao, không gây chói mắt trên màn hình OLED).
- **Màu chữ phụ & Năm tháng:** Vàng kim nhạt `#E6C280` hoặc xám bạc `#A0A0A0`.

### Kiểu chữ & Typography
- **Tiêu đề & Chữ trên màn hình (`CH-15`, D-121):** Chữ trơn, nhỏ, thanh lịch, **không dùng hộp chữ viền dày** (chỉ dùng hộp cho thẻ kết thúc hồ sơ bảo tàng `FX-21`). Font đề xuất: `Cinzel` hoặc `Playfair Display` cho nét cổ điển phương Tây; `Be Vietnam Pro` cho văn bản tiếng Việt.
- **Phụ đề (Subtitles, D-029):**
  - Kích thước `48px`, căn giữa đáy tại `y = 1460` (với bản dọc 1080x1920) để không đè vào vùng an toàn của UI TikTok/Reels.
  - Điểm tập trung mắt nhìn (Focal point): `y = 860`.
  - Tuyệt đối không để chữ phụ đề đè lên khuôn mặt nhân vật hoặc chi tiết cốt lõi của cổ vật.

### Quy chuẩn Chuyển động & Chống chết hình (Anti-Freeze, `CH-15`)
- Mọi cảnh quay hiện vật tĩnh phải có chuyển động máy có chủ đích:
  - **Macro Push-in:** Đẩy chậm vào chi tiết hoa văn, nét khắc để tạo cảm giác khám phá.
  - **Slow Pan:** Lia chậm theo chiều ngang của cuộn tranh hoặc thân bình gốm.
  - **Quy tắc Anti-Freeze:** Thời lượng tĩnh tối đa không vượt quá 3 giây.

---

## 2. Bản sắc Âm thanh & Giọng đọc (Audio & Sonic Identity)

### Thiết kế Nhạc nền (BGM, D-117, D-132, D-135)
- Mọi video bắt buộc có nhạc nền xuyên suốt và nhạc kết thúc đặc trưng.
- Thể loại: Nhạc cụ mộc phương Đông tĩnh lặng (đàn tranh, sáo trúc, tỳ bà phối cùng piano/cello ambient nhẹ nhàng), tạo không gian tĩnh tâm như bước vào một gian trưng bày cổ vật thanh tịnh.
- Độ lớn: Nhạc nền mix lùi sau giọng đọc (−22 dB đến −25 dB), không tranh chấp dải tần với giọng thuyết minh.

### Thư viện Tiếng động (`SFX-01` đến `SFX-08`, `CH-11`, D-039)
- Sử dụng bộ tiếng động tiêu chuẩn đã chuẩn hóa:
  - `SFX-01_whoosh-soft`: Chuyển cảnh nhẹ nhàng.
  - `SFX-02_chime`: Xuất hiện thẻ dữ kiện hoặc chi tiết đặc biệt.
  - `SFX-07_linger`: Ngân vang sâu lắng khi chốt một câu hỏi triết học.
  - `SFX-08_bowl`: Tiếng chuông xoay Tây Tạng / chuông đồng thiền ngân sâu cho các hiện vật Phật giáo.

### Giọng đọc & Tốc độ phát ngôn (`CH-8`, D-025, D-114)
- **Giọng tiếng Anh:** Giọng mẫu `Nichalia Schwartz` (ElevenLabs v4, điềm đạm, ấm áp, nhịp điệu tự nhiên).
- **Tốc độ chuẩn:**
  - Tiếng Anh: 130 – 140 từ/phút (WPM).
  - Tiếng Việt: 140 – 150 từ/phút (WPM).
- **Chuẩn âm lượng xuất xưởng:** Tích hợp đạt chuẩn −14 LUFS (True Peak ≤ −1.0 dB).
