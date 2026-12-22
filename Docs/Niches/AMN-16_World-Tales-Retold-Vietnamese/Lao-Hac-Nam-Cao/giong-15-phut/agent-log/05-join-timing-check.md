# AGENT 5/10 — GHÉP JOINED-VOICE + TIMING LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:38 Asia/Saigon.
- Phạm vi: ghép `joined-voice.wav` theo thứ tự 145 VO + khoảng lặng +
  nhạc show-meme VO-062, ghi `timing.json`/`timing.csv`.
  CHƯA xuất MP3 cuối, CHƯA loudnorm cuối, chưa nhạc nền toàn tập.

## 1. Check chéo Agent 3+4 trước khi ghép — ĐẠT
- `timing-part1.json` (73 lines, errors=[]) + `timing-part2.json`
  (72 lines, errors=[]): mã VO-001..VO-145 liên tục, không thiếu/trùng.
- Trường code/scene/speaker/voice/expr/speed/pitch/gain/target_cps/
  text/tts_text/note khớp `lines-voice.json` 145/145.
- SHA-256 + bytes của 145 file `vo/*.wav` khớp timing 145/145;
  duration đo từ wav khớp `dur_s` (lệch ≤0,001s).
- Tổng giọng đo lại theo mẫu: **836,004s = 13:56,00** — khớp đúng
  Agent 3 (400,129s) + Agent 4 (435,875s). Tất cả wav 48 kHz mono.

## 2. Khoảng lặng (đúng quy định bàn giao)
- Cùng cảnh cùng người 0,28s ×7; đổi người 0,38s ×73;
  đổi cảnh 0,65s ×42; đổi cảnh vào cảnh ≥45: 0,80s ×20; cuối 1,0s ×1.
- "Người" = speaker bỏ phần trong ngoặc (Ông giáo (dẫn) = Ông giáo);
  khác bản toàn tập cũ (so chuỗi nguyên văn) ở đúng 1 chỗ VO-111
  Ông giáo → Ông giáo (dẫn) cùng cảnh 46: tính cùng người 0,28s
  thay vì 0,38s.
- Tổng khoảng lặng (gồm intro/tail show-meme): 79,366s.

## 3. Show-meme VO-062 — cửa sổ đúng 12,6s
- Cửa sổ 364,084s → 376,684s, thay khoảng lặng đổi cảnh quanh đoạn
  show: bắt đầu ngay khi VO-061 (cảnh 27) kết thúc, VO-063 (cảnh 28)
  bắt đầu đúng cuối cửa sổ, nhạc tắt hẳn khi vào cảnh 28.
- Giọng VO-062 (7,234s, nguyên tốc độ, không kéo chậm) vào ở +1,20s
  trong cửa sổ (onset 365,284s); gap_after VO-061 = 1,20s (nhạc mở),
  gap_after VO-062 = 4,166s (nhạc kết).
- Nhạc: `../meme-cau-vang/nhac-meme-cau-vang-quay-bar.wav`
  (7,742s, stereo 48 kHz, SHA-256
  `5a2fb6cf0856fcf77c4090eb1a48c6a7c6a93e87fb6fd170a9ae737499004618`),
  downmix mono, loop lấp 12,6s (crossfade 30ms tại điểm nối loop),
  gain −8 dB phần mở/kết, duck −16 dB dưới giọng (ramp 0,35s hai phía),
  fade-in 0,4s, fade-out 0,9s cuối cửa sổ.
- Đo RMS trên bản ghép: nhạc mở 0,031; giọng+nhạc duck 0,111;
  nhạc kết 0,033; 0,3s cuối cửa sổ 0,005 (fade về gần 0).

## 4. Kết quả ghép — ĐẠT
- Script tái chạy: `giong-15-phut/join_voice.py` (tự check chéo
  Agent 3+4 trước khi ghép, assert tổng giọng 836,004s).
- `joined-voice.wav`: pcm_s16le 48 kHz mono, 87.875.560 byte,
  SHA-256 `6479fcbabe8e4e91e25444ca378ad327c9e56558b94254ccd05c87716990be63`,
  peak 0,6688 (−3,49 dB, không clipping), decode toàn file 0 lỗi.
- **Tổng duration dự kiến: 915,370s = 15:15,37**
  (giọng 836,004 + lặng/nhạc show 79,366). Vượt mốc 15:00 khoảng
  15,4s vì khoảng lặng theo quy định cộng lại 79,366s, nhiều hơn
  phần ~64s Agent 4 ước còn lại; không tự cắt giọng/lặng để ép
  15:00 — Agent QC/owner quyết nếu cần rút.
- Kiểm chứng độc lập: onset tăng dần 145/145; tổng dur+gap khớp
  duration file; mọi đoạn giọng ngoài VO-062 khớp file nguồn tại
  onset (lệch ≤1 LSB do lượng tử hóa); khoảng lặng đo RMS = 0.
- `timing.json` (130.131 byte, SHA-256
  `70075fabb77eb038485311bd9a6750a3260e37293772e30b982e45247f644c92`):
  meta (tổng giọng/lặng/duration, luật gap, chi tiết show-meme,
  hash joined) + 145 lines gồm scene/speaker/voice/expr/speed/pitch/
  gain/target_cps/text/tts_text/note/file/dur_s/onset_s/end_s/
  gap_after_s/gap_type/chars/words/chars_per_sec/sha256_wav.
- `timing.csv` (36.746 byte, SHA-256
  `33ea4ff3b04c3e21508057cc393deaab2a3fd0d2ed66039dd00c5833cf31e949`):
  145 dòng, cột code/scene/speaker/voice/speed/pitch/gain_db/dur_s/
  onset_s/end_s/gap_after_s/gap_type/chars/chars_per_sec/text.
- Lưu ý quota đĩa: lúc ghép đĩa hết quota (lỗi 122) dù còn trống
  vật lý; đã purge pip cache (127MB, tái tạo được) và ghi wav dạng
  sparse (seek qua khoảng lặng toàn 0) — nội dung/SHA file không đổi,
  nhưng quota vẫn rất sát; bước xuất MP3 cuối cần để ý chỗ trống.
- Chưa QC nghe bằng tai người (Agent QC sau đảm nhiệm).

## KẾT LUẬN AGENT 5: ĐẠT
145/145 VO đã ghép đúng thứ tự + khoảng lặng quy định + show-meme
12,6s nhạc duck/fade tắt khi vào cảnh 28; tổng dự kiến
**915,370s (15:15,37)**; timing.json/csv đầy đủ onset/gap/duration/
text để Agent sau loudnorm/xuất MP3/QC dùng. Chưa MP3 cuối,
chưa loudnorm cuối theo đúng nhiệm vụ.
