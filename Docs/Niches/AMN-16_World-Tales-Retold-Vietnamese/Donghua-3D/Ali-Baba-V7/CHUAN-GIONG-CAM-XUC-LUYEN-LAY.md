# Chuẩn giọng cảm xúc / luyến láy / cân âm / sạch nối — AMN-16

Chốt từ duyệt mẫu Cassim v6/v7 và mẫu tất cả vai v8 (2026-12-21). Áp cho mọi tập kể chuyện AMN-16, không chỉ Ali Baba.

## 1. Nguyên nhân giọng phẳng (đã đo)

- Thẻ biểu cảm ghi trong hồ sơ nhưng không truyền vào TTS; mỗi nhân vật một speed/pitch/gain cố định toàn tập → câu tham, hoảng, đe dọa, tuyệt vọng đọc phẳng như câu thường, nghe chán gây ngủ.
- Trừ gain thì thầm −7/−8 dB mà không chuẩn hóa từng dòng → dòng thì thầm tụt −27 đến −29 LUFS, nhỏ xíu không nghe được dù tổng tập đạt −14,7 LUFS nhờ narrator/hô kéo lên.
- Xung click ở đầu mỗi đoạn khi xử lý pitch/gain (mẫu đầu đoạn nhảy tới −1,0) → tiếng tách tạch tại điểm nối.

## 2. Chuẩn diễn cảm xúc (mỗi dòng một thẻ diễn thật)

- Mỗi dòng thoại mang thẻ: cảm xúc + cường độ + điểm nhấn chữ + ngắt nghỉ, và thẻ phải được truyền vào khâu sinh giọng (text có dấu nhấn/ngân kéo, speed, pitch, gain riêng từng dòng), không chỉ ghi hồ sơ.
- Speed biến thiên theo cảnh, tham chiếu mẫu đã duyệt: lạnh lùng/tuyệt vọng 104–112 (không hạ xuống 78–88 gây ì/chậm), thường 118–130, sốc/tham 128–140, hoảng loạn 140–146. Tốc độ tự nhiên, cảm xúc bằng nhấn chữ/ngắt nghỉ/cao độ chứ không kéo chậm toàn câu.
- Pitch biến thiên theo cảnh quanh pitch khóa nhân vật: trầm đe dọa/hô lệnh −0,10 đến −0,16, sốc/hoảng +0,10 đến +0,24, ngọt giả thương nhân gần pitch gốc. Một giọng khóa/nhân vật toàn tập; vợ Ali/vợ Cassim cùng giọng nền phải tách pitch rõ (tham chiếu 1,14–1,20 so với 0,88–0,92).
- Luyến láy nghe thấy được: ngân/kéo nhẹ từ khóa cảm xúc trong text (ví dụ "Từ nayyy...", "Trời ơơi...", "MỞ RAAA!"), lên xuống cao độ theo cụm, vibrato nhẹ f=6 Hz depth 0,35–0,65. Không hát lố, không méo chữ, cảnh nghiêm không diễn gây cười.
- Nhịp thoại có điểm nhấn bất ngờ, không đều đều: cụm ngắn dồn dập xen ngắt nghỉ 0,10–0,22 s; hô lệnh to uy quyền dứt khoát, thì thầm thật nhưng vẫn nghe rõ (xem mục 3).
- Mẫu duyệt bắt buộc trước khi thay toàn tập: một mẫu nhân vật chính + một mẫu tất cả vai; chủ kênh nghe duyệt mới áp toàn tập, đo lại duration từng dòng và khóa lại timeline hình/sub/karaoke, QC lại toàn tập.

## 3. Chuẩn cân âm lượng

- Chuẩn hóa loudness từng dòng trước khi ghép (tham chiếu loudnorm I=-16 LUFS, TP=-2 cho từng dòng), thì thầm có sàn nghe rõ: không trừ gain thì thầm quá −3 dB so với dòng thường, bù gain +3 đến +5 dB cho dòng nhỏ.
- Nén nhẹ thoại (acompressor threshold=-16 dB, ratio=4, attack=3, release=90), limiter chống vỡ TP ≤ −1,5 dB.
- Toàn tập loudnorm 2 pass mục tiêu khoảng −14,5 LUFS, TP −1,5 dB; đo từ file render thật, kiểm cả dòng nhỏ nhất chứ không chỉ tổng tích hợp.
- Nhạc nền tự soạn khoảng 10–15% đo trong mix thật, duck dưới thoại, nâng ở cao trào.

## 4. Chuẩn sạch điểm nối (khử tách tạch)

- Mỗi đoạn: adeclick, fade-in 35 ms, fade-out 30 ms trước khoảng lặng.
- Ghép đoạn bằng crossfade 30 ms (acrossfade tri/tri) tại mọi điểm nối, không concat cứng.
- Declick toàn file trước loudnorm cuối; QC waveform: không còn xung nhảy biên độ tại điểm nối, spectrogram không còn vạch dọc click.
- Kiểm sample rate gốc của TTS trước pitch-shift, resample tường minh 48 kHz; sau pitch kiểm duration/tốc độ nói.

## 5. Mẫu tham chiếu đã duyệt

- Cassim v6 sinh khí (28,9 s) → v7 sạch nối: −15,83 LUFS, TP −1,72 dB, 0 điểm nhảy biên độ >0,3 tại điểm nối.
- Tất cả vai v8 (narrator, Ali, thủ lĩnh hô/giận/ngọt, Morgiana thì thầm/quyết đoán, vợ Ali, vợ Cassim, Mustapha, cướp thì thầm/hoảng, con trai Ali): 65,99 s, −14,79 LUFS, TP −1,72 dB, SHA-256 `b2a98b9d4b7cd47cbbf0d54012aa544dbda360b3be6ebcfede95a4b3dc9e6b51`. Chưa thay toàn tập, chờ chủ kênh nghe duyệt.
- Chưa QC nghe bằng tai người ở khâu máy; chủ kênh nghe duyệt mẫu là cổng cuối trước khi áp toàn tập/đăng.
