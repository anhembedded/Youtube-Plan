# AGENT 6/10 — MP3 CUỐI + LOUDNESS LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:47 Asia/Saigon.
- Phạm vi: check chéo Agent 5, xuất MP3 cuối 192 kbps 48 kHz stereo,
  chuẩn hóa ~-14 LUFS / TP ~-1 dBTP bằng gain+limiter đo lặp trên MP3
  cuối như bản toàn tập, adeclick, metadata title/artist. Không đổi
  duration/nội dung, không xóa source; file tạm ở /tmp vì quota đĩa sát.

## 1. Check chéo Agent 5 — ĐẠT
- `joined-voice.wav`: pcm_s16le 48 kHz mono, 87.875.560 byte,
  duration 915,369958s = 15:15,37 (khoảng 15 phút đạt),
  SHA-256 `6479fcbabe8e4e91e25444ca378ad327c9e56558b94254ccd05c87716990be63`
  khớp log Agent 5.
- `timing.json`/`timing.csv` SHA-256 khớp log Agent 5
  (`70075fab…`, `33ea4ff3…`); 145 lines VO-001..VO-145, onset tăng dần
  145/145, tổng giọng 836,004s + lặng/show-meme 79,366s = 915,370s,
  dòng cuối VO-145 end 914,370 + gap 1,0 = 915,370. `vo/` và `raw/`
  đủ 145/145 file.
- Đo nguồn (loudnorm): I = -19,33 LUFS, TP = -3,49 dBTP, LRA = 2,5 LU.
  Peak mẫu -3,49 dB tại 56,51s, không clipping; adeclick đơn lẻ không
  đổi peak/mean (-3,5 / -19,0 dB).

## 2. Chuẩn hóa — gain+limiter, đo lặp trên MP3 cuối
- Chuỗi như bản toàn tập: `volume=<gain>dB,
  alimiter=limit=0.891:attack=5:release=50:level=false, adeclick,
  aresample=48000`, libmp3lame 192k, 48 kHz, stereo.
- Phát hiện khi đo lặp: mono→stereo mặc định của ffmpeg giảm
  -3,01 dB/kênh, nên gain +5,50/+5,79 dB cho I = -14,29/-14,11 LUFS
  nhưng TP MP3 chỉ -3,35/-3,31 dBTP (tăng gain nữa TP vẫn kẹt ~-3,33
  vì limiter + chia kênh). Bản toàn tập cũ cũng vậy trên file thật
  (sample peak -4,1 dB) dù comment script ghi TP -1,01.
- Cách xử lý giữ đúng mục tiêu đo trên MP3 cuối mà không nén động học:
  nhân đôi mono nguyên mức `pan=stereo|c0=c0|c1=c0` (dual-mono) và hạ
  gain tương ứng. Mức RMS/kênh ngang bản toàn tập, crest factor gốc
  được giữ, limiter chỉ chặn đỉnh.
- Vòng đo lặp trên MP3 cuối:
  - gain +2,35 dB → I = -14,24 LUFS, TP = -1,40 dBTP, LRA = 2,5.
  - gain +2,59 dB → **I = -14,00 LUFS, TP = -1,27 dBTP, LRA = 2,5** — hội tụ.

## 3. MP3 cuối — ĐẠT
- `Lao-Hac-giong-15-phut.mp3`: mp3 192 kbps, 48 kHz, stereo,
  duration 915,369958s = **15:15,37** (bằng đúng nguồn, không đổi),
  21.970.532 byte (~20,95 MiB),
  SHA-256 `ab7bf4d74596ff872960511a2e2c316dee1c45e8b871b62df3d96d6d35e5298b`.
- **I = -14,00 LUFS, TP = -1,27 dBTP, LRA = 2,5 LU** (loudnorm đo
  trên chính MP3 cuối). Decode toàn file 0 lỗi.
- Metadata: title = "Lão Hạc (Nam Cao) — giọng bản 15 phút (chưa nhạc
  nền/video)", artist = "Truyện Thế Giới".
- `meta.json` đã ghi cùng thư mục (duration/size/SHA/LUFS/TP/LRA,
  nguồn, phương pháp, ghi chú owner).
- Chưa nhạc nền toàn tập/video; chưa QC nghe bằng tai người
  (Agent QC sau + owner nghe duyệt).

## 4. Ghi chú owner cho QC sau đối chiếu (nhấn lại 2026-12-23)
- **Hài phải hài cho đỉnh, meme GenZ mạnh nửa đầu, bi chảy nước mắt
  cuối, cắt meme từ cảnh 45.**
- QC sau đối chiếu MP3 theo đúng tiêu chí này (mức hài/meme nửa đầu,
  độ bi cuối, không còn meme từ cảnh 45).
- Bước loudness Agent 6 không đổi nội dung MP3: chỉ gain+limiter+
  adeclick+metadata, duration/nội dung giữ nguyên từ Agent 5.

## KẾT LUẬN AGENT 6: ĐẠT
MP3 cuối 15:15,37, 192 kbps/48 kHz/stereo, -14,00 LUFS / -1,27 dBTP /
LRA 2,5, SHA-256 `ab7bf4d7…`, meta.json + log đã ghi; sẵn sàng cho
Agent QC/owner nghe duyệt.
