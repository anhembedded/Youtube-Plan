# Checklist mẫu giọng cảm xúc/luyến láy Lão Hạc — chờ owner duyệt

## Lỗi owner bắt (2026-12-23)
Giọng chưa đạt độ chính, không cảm xúc, không luyến láy; script có ý hài nhưng người đọc không diễn tả hết cái hài.

## Nguyên nhân gốc (đã kiểm chứng trong file)
- [x] Script `05-brief-script-v3-15-phut.md` trước đây chỉ có nhãn [MEME], không thẻ cảm xúc từng câu.
- [x] Thẻ `expr` trong `giong-15-phut/lines-voice.json` là nhãn chung lặp lại và không được đưa vào TTS; TTS chỉ nhận text + vài từ viết hoa.
- [x] Tốc độ cũ 126–142, ép tempo về ~18,5 ký tự/giây: punchline đọc lướt như câu thường.
- [x] Compressor + loudnorm từng dòng làm phẳng động lực (đo mẫu cũ: động lực p90–p10 = 7,5 dB, LRA 2,0).

## Đã sửa script
- [x] Thêm mục "THẺ CẢM XÚC / DIỄN GIỌNG v2" vào `05-brief-script-v3-15-phut.md`: ký hiệu [ngắt]/[NHẤN]/[lên]/[xuống]/[cười trong giọng]/[nghẹn], đường cong cảm xúc cảnh 01–64, thẻ chi tiết VO-001/002/004/005/006/008/143, khóa giọng từng nhân vật.
- [x] Quy định bắt buộc: tách mệnh đề diễn riêng khi sinh giọng (setup nhanh → ngắt → punchline chậm/nhấn), không sinh cả câu một tốc độ; bỏ compressor mạnh + loudnorm từng dòng.

## Mẫu giọng sinh từ thẻ mới
- [x] 27 mệnh đề diễn riêng: hook bi→hài (VO-001), danh xưng cậu Vàng (VO-004), lão Hạc thủ thỉ/sòng phẳng (VO-005/006), punch cổ đông bốn chân (VO-008), ví mỏng ý kiến dày (VO-002), bi "một người như thế ấy" (VO-143).
- [x] Tốc độ nền hạ: ông giáo 114–126 theo mệnh đề (setup nhanh, punch chậm), lão Hạc 108–116; pitch từng mệnh đề 0,90–1,14 (lên ở punch, xuống ở bi/thủ thỉ); tempo kéo riêng mệnh đề nhấn; ngắt thật 0,2–0,5s trước punchline (silencedetect thấy 30 khoảng lặng ≥0,25s).
- [x] Giữ động lực: không compressor/loudnorm từng dòng, chỉ gain diễn ±2 dB theo mệnh đề + limiter; đo mẫu mới động lực p90–p10 = 14,8 dB (cũ 7,5), LRA 3,2 (cũ 2,0), −14,21 LUFS / TP −1,14 dBTP, decode scan đạt.
- [x] File: `Lao-Hac-mau-giong-cam-xuc-luyen-lay-v2.mp3` (71,58s) + `Lao-Hac-mau-giong-CU-de-so-sanh.mp3` (55,26s, cùng đoạn text) + `acting-map-v2.json` (bản đồ diễn từng mệnh đề). Bản chậm 84s giữ riêng để so nhịp.

## Giới hạn thật / chờ owner
- [ ] Chưa QC nghe bằng tai người — owner nghe mẫu v2 so với bản cũ rồi duyệt: độ hài, luyến láy, nhịp có bị chậm không.
- [ ] Diễn đạt này dài hơn bản cũ ~30% trên cùng text (71,6s so 55,3s): nếu áp toàn tập, video sẽ dài hơn 15:15 đáng kể. Owner duyệt mẫu xong cần chốt: cắt bớt script để giữ ~15 phút, hay chấp nhận dài hơn. Không ép nhanh lại.
- [ ] Chưa sinh lại toàn tập, chưa ghép video, chưa đăng. Duyệt mẫu xong mới viết thẻ chi tiết cho đủ 145 câu và sinh lại toàn bộ theo mệnh đề.
