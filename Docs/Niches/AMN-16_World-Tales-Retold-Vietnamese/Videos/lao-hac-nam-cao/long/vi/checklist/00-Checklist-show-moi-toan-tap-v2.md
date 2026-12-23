# Checklist — Show meme Cậu Vàng mới + toàn tập Lão Hạc 15 phút (test v2)

Ngày: 2026-12-23 · Trạng thái: **chờ owner duyệt final — chưa đăng**

## Đoạn show mới (6 meme owner duyệt)
- [x] Đúng 6 meme mới: 1 Idol ra mắt (nối vào) → 2 DJ Cậu Vàng → 3 Nhảy giữa không trung → 4 Ngầu đẳng cấp → 5 Cúi chào superstar → 6 Hết show, về nhà ăn cơm (nối ra)
- [x] Nối vào: cảnh 27 idol của trẻ con → thảm đỏ idol ra mắt; lời dẫn VO-062 trên nhạc duck sẵn
- [x] Nối ra: hình 6 chạy về bát cơm rạng sáng → cảnh 28 đêm lão không ngủ
- [x] Hiệu ứng: zoom nảy + rung giật theo beat 124 BPM, sparkle phép thuật, viền glow đổi màu, crossfade + flash chuyển hình, nhãn pill dưới hình không đè mặt
- [x] Nhạc synth tự tạo tránh bản quyền (đã duck trong MP3 giọng, không nhân đôi)
- [x] Chỉ cảnh hài nửa đầu, cắt meme từ cảnh 45; không rượu bia/người/chữ lạ trong tranh
- [x] Ngang 1280×720 + dọc 1080×1920 (dọc né rail TikTok phải, đáy trống né caption), 12,6 giây, 30fps, H.264 High/yuv420p, decode scan đạt
- [x] QC trực quan 6/6 hình ngang + 3 khung dọc: mặt/chữ rõ, trọn chủ thể

## Toàn tập test ngang v2
- [x] 915,37 giây (15:15,37), 1280×720, 30fps, H.264 High/yuv420p, AAC 48kHz stereo
- [x] Show mới chèn đúng cửa sổ 364,084–376,684s sau cảnh 27, không lệch timing giọng/phụ đề phần sau
- [x] Phụ đề karaoke vùng trên, màu theo người nói; cue show không trùng (đã bỏ cue ASS trùng, giữ phụ đề trong clip show)
- [x] Inset/badge khóa dòng thoại, chuyển cảnh fade 0,15s giữa cảnh (hard-cut vào/ra show)
- [x] Loudness −14,00 LUFS / TP −1,28 dBTP (đo loudnorm trên file cuối)
- [x] Decode scan toàn file đạt; QC khung 5s / trước show / trong show / sau show / giữa / cuối đạt
- [x] SHA-256 toàn tập: e55e3473f0e125e03da90641a66b57e700290eccae53c2f54ce79dbf514c598a

## Giới hạn thật / chờ duyệt
- [ ] Đây là bản TEST 720p FFmpeg, chưa phải vidkit final 1920×1080
- [ ] Chưa QC nghe bằng tai người (giọng/meme/hài đỉnh chờ owner nghe phán)
- [ ] Chưa thumbnail/gói đăng bản này; chưa đăng ở đâu
- [ ] Bản dọc toàn tập chưa ghép lại với show mới (đã có clip show dọc riêng)
- Lưu ý: file test-ngang.mp4 cũ hỏng dữ liệu từ ~158s (header ghi 915s nhưng chỉ decode được 4.750 khung) — bản v2 này ghép lại từ timeline/asset gốc, không dùng file hỏng.
