# Checklist mẫu giọng Lão Hạc v3 — chờ owner nghe duyệt

Owner chốt: giọng v2 chưa đạt, sửa mẫu tiếp (2026-12-23).

## V3 khác v2 ở đâu
- [x] Viết lại chữ để TTS diễn thay vì chỉ đổi pitch/tempo: câu cảm thán, hỏi–đáp ("Là ai? Cậu Vàng chứ ai!"), lặp nhấn ("sai! Sai bét!", "Khóc! Khóc như..."), cười trong giọng ("Hì!"), đệm thân mật của lão Hạc ("Này, cậu Vàng... ăn đi cậu", "không ai tranh của cậu đâu").
- [x] Bẻ cao độ lên/xuống TRONG từng câu (3 đoạn pitch nội suy, crossfade 40ms): punchline vuốt lên 1.06→1.20, câu bi/thủ thỉ rơi xuống 0.92→0.84. V2 pitch cố định cả mệnh đề nên vẫn phẳng/artificial.
- [x] Tương phản tốc độ mạnh hơn: setup 124–128, punch 116–122, bi 104–112; gain diễn −2…+2,5 dB; ngắt 0,3–0,85s trước punchline.
- [x] Giữ khóa giọng: Ông giáo `avocado_v2:vd2_smoky_teacup`, Lão Hạc `avocado_v2:magnus`. Không compressor/loudnorm từng dòng.
- [x] 29 mệnh đề diễn riêng (v2: 27), bản đồ diễn `acting-map-v3.json`, script dựng `build_v3.py` (chạy lại được, resume raw3/).

## Đo kiểm chứng
- [x] File `Lao-Hac-mau-giong-cam-xuc-luyen-lay-v3.mp3`: 91,21s, −14,85 LUFS / TP −1,36 dBTP / LRA 2,8, decode scan đạt.
- [x] 47 khoảng lặng ≥0,25s (v2: 31) — ngắt diễn rõ hơn.
- [ ] Chưa QC nghe tai người: owner nghe v3 so v2/cũ, duyệt độ hài, luyến láy, có bị gượng ở chỗ vuốt pitch/cười "Hì!" không.

## Đánh đổi độ dài (cần owner chốt sau khi duyệt mẫu)
- Mẫu v3 dài 91,2s so v2 71,6s trên cùng đoạn truyện (thêm chữ diễn + ngắt). Áp nguyên cách này toàn tập sẽ dài hơn 15 phút đáng kể.
- Nếu duyệt v3: đề xuất cắt ~23–30% chữ lan man trong script, giữ hài đỉnh nửa đầu + bi cuối, giữ video quanh 15:30; hoặc chấp nhận dài hơn. Không ép nhanh lại.
- Chưa sinh giọng toàn tập, chưa ghép video, chưa đăng.
