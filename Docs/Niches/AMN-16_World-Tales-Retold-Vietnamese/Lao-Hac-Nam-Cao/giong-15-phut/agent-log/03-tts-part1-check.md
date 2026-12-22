# AGENT 3/10 — TTS PHẦN 1 (VO-001..VO-073) LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:31 Asia/Saigon.
- Phạm vi: sinh giọng + xử lý VO-001..VO-073, đo duration, ghi timing.
  KHÔNG ghép MP3 cuối, KHÔNG làm VO-074 trở đi.

## 1. Check chéo Agent 2 trước khi sinh giọng — ĐẠT
- `lines-voice.json`: 145 objects, 83.326 byte, SHA-256
  `6d68c44ac36e9d03bdd4272d3e1a7287928f419664d9b19b67389468d0563e5a`
  — khớp đúng log Agent 2 (`agent-log/02-voice-map-check.md`).
- VO-001..VO-073: mã liên tục không thiếu/trùng; 7.264 ký tự / 1.658 từ;
  ước theo target_cps = 401,52s. Voice: ông giáo
  `avocado_v2:vd2_smoky_teacup` 46 câu (gồm VO-062 show-meme), lão Hạc
  `avocado_v2:magnus` 23, vợ ông giáo `avocado_v2:myrtle` 2,
  hàng xóm `avocado_v2:ronan` 2. Speed 126–142, pitch 0,86–1,15,
  gain 5 dB ×60 / 6 dB ×13, target_cps 17,2–18,8.
- tts_text chỉ đổi case so với text ở 73/73 câu (lowercase bằng nhau),
  không câu rỗng. Scene chuỗi `27-show-meme` ở VO-062 được giữ nguyên.

## 2. Pipeline (đúng bản toàn tập)
Script tái chạy/resume: `giong-15-phut/build_tts_part1.py`
(mô phỏng `giong-toan-tap/build_giong_toan_tap.py`):
`/opt/hatch/bin/tts speak --language vi` đúng voice/speed/tts_text từng câu
(test VO-001 trước, đạt, rồi chạy 73 câu song song 5 luồng; VO-001 resume raw)
→ trim lặng -42 dB hai đầu → adeclick + fade-in 0,035s →
rubberband pitch theo thẻ → compressor (-16 dB, ratio 4) + gain →
chuẩn hóa từng dòng 2 vòng về -18 LUFS + limiter 0,5 →
tempo nhẹ về target_cps, clamp 0,85–1,20 (chỉ áp khi lệch >2%) →
fade cuối 0,03s + adeclick. Wav 48 kHz mono.
Resume: raw đã có >3.000 byte thì không gọi TTS lại, wav dựng lại từ raw.

## 3. Kết quả — ĐẠT 73/73, 0 câu lỗi
- `raw/VO-001.mp3`..`raw/VO-073.mp3`: 73/73 file (tổng ~7,69 MB), không file thừa.
- `vo/VO-001.wav`..`vo/VO-073.wav`: 73/73 file (tổng ~38,42 MB), không file tạm sót.
- **Tổng duration giọng phần 1: 400,129s = 6:40,13** (chưa khoảng lặng/nhạc),
  sát ước target_cps 401,52s (lệch -1,39s). Nhịp thật toàn phần
  18,15 ký tự/s; từng câu 17,2–19,34 ký tự/s.
- Câu ngắn nhất VO-052 1,143s; dài nhất VO-001 11,383s.
  VO-062 show-meme: 7,234s — nằm trong cửa sổ 12,6s, phần còn lại cho nhạc/hiệu ứng.
- Tempo áp ở 63/73 câu; chạm clamp dưới 0,85 ở 10 câu ngắn
  (VO-007, 009, 015, 020, 029, 051, 053, 054, 067, 073) — các câu này đọc
  nhanh hơn target một chút (cao nhất VO-009 19,34 ký tự/s), không kéo chậm
  quá clamp để giữ tự nhiên, đúng pipeline bản toàn tập.
- Kiểm chứng độc lập sau khi sinh: decode toàn bộ 73 wav 0 lỗi;
  duration ffprobe khớp timing (lệch tối đa 0,0005s); SHA-256 wav khớp
  timing 73/73; trường code/scene/speaker/voice/expr/speed/pitch/gain/
  target_cps/text/tts_text khớp lines-voice.json 73/73.
- Loudness đo lại trên wav cuối: trung bình -19,32 LUFS (dải -20,49..-17,99),
  true peak cao nhất -3,49 dBTP. Đây là hệ quả limiter 0,5 trong vòng
  chuẩn hóa -18 LUFS — cùng hành vi bản toàn tập đã duyệt (mẫu VO-001..010
  bản cũ đo -20,03..-18,23); bước ghép MP3 cuối sẽ gain tổng về -14 LUFS
  như bản toàn tập. Không tự đổi pipeline để tránh lệch phần 1/phần 2.
- Chưa QC nghe bằng tai người (Agent QC sau đảm nhiệm).

## 4. Đầu ra bàn giao
- `timing-part1.json` (78.207 byte, SHA-256
  `061d6d775bc652e08c81336ff61b455d7eb502f2184c2086db788d5ba4a74710`):
  meta + 73 lines gồm scene/speaker/voice/expr/speed/pitch/gain/target_cps/
  text/tts_text, raw_dur_s, dur_s, target_dur_s, tempo_factor, chars/words,
  chars_per_sec, file/raw_file, bytes, sha256_raw/sha256_wav; errors = [].
- Chưa ghép MP3 cuối theo đúng nhiệm vụ.

## 5. Duration từng câu
| Code | Cảnh | Vai | dur_s | ký tự/s | tempo |
|---|---|---|---|---|---|
| VO-001 | 1 | Ông giáo (dẫn) | 11.383 | 18.8 | 0.9324 |
| VO-002 | 2 | Ông giáo (dẫn) | 9.715 | 18.63 | 1.0 |
| VO-003 | 3 | Ông giáo (dẫn) | 9.729 | 18.5 | 0.9302 |
| VO-004 | 4 | Ông giáo (dẫn) | 9.946 | 18.5 | 0.9507 |
| VO-005 | 5 | Lão Hạc | 3.901 | 18.2 | 0.9483 |
| VO-006 | 5 | Lão Hạc | 4.670 | 18.2 | 0.9151 |
| VO-007 | 5 | Lão Hạc | 3.357 | 18.47 | 0.85 |
| VO-008 | 5 | Ông giáo (dẫn) | 5.297 | 18.5 | 0.9518 |
| VO-009 | 6 | Ông giáo | 1.810 | 19.34 | 0.85 |
| VO-010 | 6 | Lão Hạc | 3.846 | 18.2 | 0.933 |
| VO-011 | 6 | Ông giáo | 1.923 | 18.2 | 1.0927 |
| VO-012 | 6 | Lão Hạc | 4.725 | 18.2 | 0.8661 |
| VO-013 | 6 | Ông giáo (dẫn) | 4.450 | 18.42 | 1.0 |
| VO-014 | 7 | Vợ ông giáo | 4.079 | 17.9 | 1.0 |
| VO-015 | 7 | Ông giáo | 2.395 | 18.79 | 0.85 |
| VO-016 | 7 | Vợ ông giáo | 4.333 | 18.0 | 1.061 |
| VO-017 | 7 | Ông giáo (dẫn) | 6.648 | 18.5 | 0.8833 |
| VO-018 | 8 | Ông giáo | 2.418 | 18.2 | 0.9238 |
| VO-019 | 8 | Lão Hạc | 5.227 | 17.6 | 0.9124 |
| VO-020 | 8 | Ông giáo | 2.692 | 18.95 | 0.85 |
| VO-021 | 8 | Lão Hạc | 5.492 | 17.3 | 0.9608 |
| VO-022 | 8 | Ông giáo (dẫn) | 5.567 | 18.5 | 0.9624 |
| VO-023 | 9 | Ông giáo (dẫn) | 9.445 | 18.0 | 0.9385 |
| VO-024 | 10 | Ông giáo (dẫn) | 10.333 | 18.0 | 0.8934 |
| VO-025 | 11 | Ông giáo (dẫn) | 7.621 | 18.77 | 1.0 |
| VO-026 | 12 | Ông giáo (dẫn) | 8.216 | 18.5 | 0.8985 |
| VO-027 | 13 | Ông giáo | 2.363 | 18.2 | 0.9678 |
| VO-028 | 13 | Lão Hạc | 5.572 | 18.48 | 1.0 |
| VO-029 | 13 | Ông giáo | 2.086 | 18.21 | 0.85 |
| VO-030 | 13 | Lão Hạc | 5.879 | 18.2 | 0.9193 |
| VO-031 | 13 | Ông giáo (dẫn) | 4.574 | 18.58 | 1.0 |
| VO-032 | 14 | Ông giáo (dẫn) | 7.351 | 18.5 | 0.8726 |
| VO-033 | 15 | Lão Hạc | 4.670 | 18.2 | 0.9146 |
| VO-034 | 15 | Lão Hạc | 5.549 | 18.2 | 0.9242 |
| VO-035 | 15 | Lão Hạc | 2.802 | 18.2 | 0.9284 |
| VO-036 | 15 | Ông giáo (dẫn) | 6.108 | 18.5 | 0.926 |
| VO-037 | 16 | Ông giáo (dẫn) | 7.946 | 18.5 | 0.8628 |
| VO-038 | 17 | Ông giáo (dẫn) | 9.460 | 18.5 | 0.9225 |
| VO-039 | 18 | Ông giáo (dẫn) | 8.723 | 18.0 | 0.931 |
| VO-040 | 19 | Ông giáo (dẫn) | 6.555 | 18.0 | 0.9384 |
| VO-041 | 20 | Ông giáo | 3.657 | 17.5 | 0.8941 |
| VO-042 | 20 | Lão Hạc | 3.931 | 17.3 | 0.8962 |
| VO-043 | 20 | Ông giáo | 3.086 | 17.5 | 1.0763 |
| VO-044 | 20 | Lão Hạc | 4.393 | 17.3 | 0.9583 |
| VO-045 | 20 | Ông giáo (dẫn) | 4.556 | 18.0 | 0.926 |
| VO-046 | 21 | Ông giáo (dẫn) | 7.955 | 17.6 | 0.9796 |
| VO-047 | 22 | Ông giáo (dẫn) | 9.111 | 18.0 | 0.9533 |
| VO-048 | 23 | Ông giáo (dẫn) | 7.222 | 18.0 | 0.9503 |
| VO-049 | 24 | Lão Hạc | 6.005 | 17.82 | 1.0 |
| VO-050 | 24 | Ông giáo | 3.086 | 17.5 | 0.9457 |
| VO-051 | 24 | Lão Hạc | 5.572 | 17.95 | 0.85 |
| VO-052 | 24 | Ông giáo | 1.143 | 17.5 | 0.9584 |
| VO-053 | 24 | Lão Hạc | 4.901 | 17.96 | 0.85 |
| VO-054 | 24 | Ông giáo (dẫn) | 3.981 | 18.08 | 0.85 |
| VO-055 | 25 | Ông giáo (dẫn) | 8.164 | 18.86 | 1.0 |
| VO-056 | 26 | Lão Hạc | 3.086 | 17.5 | 1.0439 |
| VO-057 | 26 | Hàng xóm | 3.187 | 18.2 | 0.9475 |
| VO-058 | 26 | Lão Hạc | 4.571 | 17.5 | 0.9757 |
| VO-059 | 26 | Hàng xóm | 4.450 | 18.2 | 0.9334 |
| VO-060 | 26 | Ông giáo (dẫn) | 3.695 | 18.67 | 1.0 |
| VO-061 | 27 | Ông giáo (dẫn) | 10.054 | 18.5 | 0.8736 |
| VO-062 | 27-show-meme | Ông giáo (dẫn, trên nhạc) | 7.234 | 18.8 | 0.9252 |
| VO-063 | 28 | Ông giáo (dẫn) | 7.281 | 17.85 | 1.0 |
| VO-064 | 29 | Ông giáo (dẫn) | 9.550 | 17.8 | 0.9606 |
| VO-065 | 30 | Lão Hạc | 3.182 | 17.6 | 0.9354 |
| VO-066 | 30 | Lão Hạc | 5.455 | 17.6 | 0.9033 |
| VO-067 | 30 | Lão Hạc | 4.048 | 17.79 | 0.85 |
| VO-068 | 30 | Ông giáo (dẫn) | 5.056 | 17.8 | 0.8922 |
| VO-069 | 31 | Ông giáo (dẫn) | 6.124 | 17.8 | 0.9148 |
| VO-070 | 32 | Ông giáo (dẫn) | 6.069 | 17.3 | 0.9188 |
| VO-071 | 33 | Ông giáo (dẫn) | 6.763 | 17.3 | 0.9175 |
| VO-072 | 34 | Lão Hạc | 1.977 | 17.2 | 1.0637 |
| VO-073 | 34 | Ông giáo | 2.728 | 18.7 | 0.85 |

## KẾT LUẬN AGENT 3: ĐẠT
73/73 câu VO-001..VO-073 đã sinh giọng + xử lý đúng pipeline bản toàn tập,
tổng giọng 400,129s (6:40,13), 0 câu lỗi, timing-part1.json đầy đủ để
Agent 4 sinh phần tiếp theo / Agent ghép dùng.
