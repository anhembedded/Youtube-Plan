# AGENT 7/10 — QC KỸ THUẬT ĐỘC LẬP MP3 LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:47 Asia/Saigon.
- Phạm vi: QC kỹ thuật độc lập, **không sửa file**. Check chéo log Agent 6
  (`06-mp3-loudness-check.md`) + `meta.json` + MP3
  `Lao-Hac-giong-15-phut.mp3`, đối chiếu `timing.json` và nguồn
  `joined-voice.wav`. Đo lại bằng ffprobe/ffmpeg (loudnorm, volumedetect,
  silencedetect, decode toàn bộ) và phân tích mẫu độc lập (RMS cửa sổ
  10 ms, peak, tương quan envelope/dạng sóng với nguồn).

## 1. File / decode / đối chiếu Agent 6 — ĐẠT, khớp 100%
- SHA-256 MP3 đo lại:
  `ab7bf4d74596ff872960511a2e2c316dee1c45e8b871b62df3d96d6d35e5298b`
  — khớp log Agent 6 và `meta.json`.
- Size 21.970.532 byte — khớp. Duration 915,369958 s = **15:15,37** —
  khớp; bằng đúng nguồn `joined-voice.wav` (SHA-256 nguồn đo lại
  `6479fcba…be63`, khớp Agent 5/6; số mẫu giải mã MP3 = nguồn =
  43.937.758 mẫu/kênh, chênh 0).
- Codec mp3, 192 kbps (stream 192000 bps), 48 kHz, stereo — khớp.
  Hai kênh giống hệt nhau (L−R max = 0), đúng dual-mono Agent 6 khai.
- Metadata title = "Lão Hạc (Nam Cao) — giọng bản 15 phút (chưa nhạc
  nền/video)", artist = "Truyện Thế Giới" — khớp meta.
- **Decode toàn bộ: exit 0, 0 lỗi** (ffmpeg `-f null`, stderr rỗng).

## 2. Loudness đo lại trên MP3 cuối — ĐẠT
- loudnorm: **I = −14,00 LUFS, TP = −1,27 dBTP, LRA = 2,50 LU**,
  thresh −24,31 — khớp từng số Agent 6/meta, đúng mục tiêu ~−14 LUFS /
  TP ~−1 dBTP.
- volumedetect toàn file: mean −16,6 dB, max −1,3 dB (peak mẫu
  −1,27 dBFS tại 56,52 s). Không mẫu nào ≥ −1 dBFS, 0 mẫu clipping
  (≥0,999). Không vỡ tiếng do limiter/gain.

## 3. Khoảng lặng bất thường — ĐẠT, không có
- `silencedetect=noise=-45dB:d=0.9`: chỉ **1** khoảng lặng ≥0,9 s trong
  toàn file: 914,351–915,370 s, dài 1,019 s — chính là gap cuối 1,0 s
  thiết kế trong timing (VO-145 end 914,370 + 1,0). Không khoảng lặng
  dài bất thường nào giữa bài.
- `silencedetect=noise=-40dB:d=1.5`: 0 khoảng.
- Phân tích RMS 10 ms độc lập (ngưỡng −45/−40/−35 dB): cùng kết quả,
  khoảng lặng ≥0,9 s duy nhất là đuôi cuối 1,02–1,03 s.
- Giữa mọi gap thiết kế (trừ show-meme có nhạc): RMS < −45 dB, 0 gap
  bị lọt tiếng; đầu mọi dòng (onset + 0,3 s): RMS ≥ −40 dB ở 145/145
  dòng, không dòng nào mất tiếng/mở đầu câm.

## 4. Mean/max 5 đoạn mẫu (volumedetect, khớp RMS mẫu độc lập)
| Đoạn | Khoảng (s) | Mean (dB) | Max (dB) |
|---|---|---|---|
| Đầu | 0–30 | −16,1 | −1,9 |
| Giữa (tâm file ±15 s) | 442,685–472,685 | −16,7 | −1,6 |
| Show-meme VO-062 (cửa sổ 12,6 s) | 364,084–376,684 | −18,8 | −1,6 |
| Cao trào bi VO-143 cảnh 62 | 876,640–886,989 | −15,8 | −3,0 |
| Cuối VO-144+145+gap | 887,789–915,370 | −17,2 | −2,2 |

- Show-meme chi tiết: phần giọng VO-062 (365,284–372,518) mean
  −16,61 dB / max −1,65 dB (ngang mức giọng toàn bài, không bị nhạc
  đè); đuôi nhạc (372,518–376,684) mean −28,22 dB / max −11,47 dB —
  nhạc kết nhỏ dần đúng thiết kế, không át giọng, không cụt.
- Chênh mean giữa các đoạn ≤2,7 dB (show-meme thấp do đuôi nhạc;
  đoạn giọng thuần chênh ≤1,4 dB): mức tiếng đều đầu–giữa–cuối,
  cao trào bi không vỡ (max −3,0), cuối nhẹ hơn nhưng rõ (mean −17,2).

## 5. Onset timing khớp duration — ĐẠT
- `timing.json`: 145 dòng VO-001..VO-145, onset tăng dần, kiểm số học
  độc lập: end−onset = dur và onset = end dòng trước + gap đúng
  145/145 (sai số ≤0,002 s); tổng giọng 836,004 + gap 79,366 =
  915,370 s = duration MP3 đo lại (915,369958).
- Căn chỉnh thật MP3 ↔ nguồn: tương quan envelope RMS 10 ms = 0,993
  tại lag 0; tương quan dạng sóng tốt nhất 0,9998 tại lag +239 mẫu
  (MP3 trễ hơn nguồn 4,98 ms do mã hóa) — onset thực tế khớp timing
  trong ~5 ms, không trôi tích lũy.
- Show-meme: cửa sổ 364,084–376,684 (12,6 s), giọng vào 365,284,
  cảnh 28 bắt đầu đúng 376,684 — khớp timing.

## 6. Đầu/cuối không cắt cụt — ĐẠT
- Đầu: tiếng đầu tiên ≥−45 dB (RMS 10 ms) tại 0,04 s (nguồn WAV
  0,03 s; chênh ~5–10 ms là trễ mã hóa MP3), RMS tăng dần
  −48,5 → −21,0 → −12,9 → −10,0 dB trong 0,03–0,07 s: mở đầu tự
  nhiên, không cắt vào âm đầu, không lặng đầu thừa.
- Cuối: tiếng cuối ≥−45 dB kết thúc 914,34 s (VO-145 end thiết kế
  914,370), sau đó lặng 1,02 s tới hết file 915,370: câu cuối trọn,
  có đuôi lặng đúng thiết kế, không cụt giữa chừng.

## 7. Ghi chú (không phải lỗi)
- Chưa QC nghe bằng tai người (nội dung/hài/meme/bi, phát âm) — thuộc
  QC nội dung sau + owner nghe duyệt, ngoài phạm vi kỹ thuật này.
- Dual-mono: stereo hai kênh giống hệt; đúng khai báo Agent 6, phát
  bình thường mọi thiết bị.

## KẾT LUẬN AGENT 7: ĐẠT (kỹ thuật)
MP3 15:15,37, 21.970.532 byte, SHA-256 `ab7bf4d7…`, decode 0 lỗi,
−14,00 LUFS / −1,27 dBTP / LRA 2,50, không lặng bất thường, mean/max
5 đoạn đều và không vỡ, onset khớp timing trong ~5 ms, đầu/cuối
không cắt cụt. Mọi số Agent 6/meta đối chiếu khớp. Sẵn sàng cho QC
nội dung/owner nghe duyệt.
