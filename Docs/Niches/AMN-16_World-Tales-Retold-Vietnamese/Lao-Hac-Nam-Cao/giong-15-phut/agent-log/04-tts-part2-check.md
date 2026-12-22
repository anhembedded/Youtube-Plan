# AGENT 4/10 — TTS PHẦN 2 (VO-074..VO-145) LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:36 Asia/Saigon.
- Phạm vi: sinh giọng + xử lý VO-074..VO-145, đo duration, ghi timing.
  KHÔNG ghép MP3 cuối.

## 1. Check chéo Agent 3 trước khi sinh giọng — ĐẠT
- `timing-part1.json`: 78.207 byte, SHA-256
  `061d6d775bc652e08c81336ff61b455d7eb502f2184c2086db788d5ba4a74710`
  — khớp đúng log Agent 3 (`agent-log/03-tts-part1-check.md`); 73 lines,
  errors = [], tổng dur_s cộng lại = 400,129s khớp meta.
- `lines-voice.json`: 83.326 byte, SHA-256
  `6d68c44ac36e9d03bdd4272d3e1a7287928f419664d9b19b67389468d0563e5a`
  — khớp log Agent 2/3. Trường code/scene/speaker/voice/expr/speed/pitch/
  gain/target_cps/text/tts_text của timing-part1 khớp lines-voice 73/73.
- File phần 1: raw 73/73 mp3 + vo 73/73 wav, SHA-256 khớp timing 146/146,
  không file thừa.
- Phần 2 đầu vào: VO-074..VO-145 liên tục không thiếu/trùng, cảnh 34–64,
  7.515 ký tự / 1.728 từ, ước theo target_cps = 436,50s. Voice: ông giáo
  `avocado_v2:vd2_smoky_teacup` 46 câu, lão Hạc `avocado_v2:magnus` 20,
  Binh Tư `avocado_v2:hubert` 5, vợ ông giáo `avocado_v2:myrtle` 1.
  Speed 124–138, pitch 0,86–1,02, gain 5 dB ×48 / 6 dB ×24,
  target_cps 16,8–18,0. tts_text chỉ đổi case so với text ở 72/72 câu,
  không câu rỗng. Trước khi chạy chưa có file raw/vo nào của phần 2.

## 2. Pipeline (cùng hệt phần 1)
Script tái chạy/resume: `giong-15-phut/build_tts_part2.py` — sao từ
`build_tts_part1.py`, diff chỉ đổi dải mặc định 74–145, meta part=2 và tên
`timing-part2.json`; toàn bộ xử lý giữ nguyên:
`/opt/hatch/bin/tts speak --language vi` đúng voice/speed/tts_text từng câu
(test VO-074 trước, đạt 5,698s, rồi chạy 72 câu song song 5 luồng;
VO-074 resume raw) → trim lặng -42 dB hai đầu → adeclick + fade-in 0,035s →
rubberband pitch theo thẻ → compressor (-16 dB, ratio 4) + gain →
chuẩn hóa từng dòng 2 vòng về -18 LUFS + limiter 0,5 →
tempo nhẹ về target_cps, clamp 0,85–1,20 (chỉ áp khi lệch >2%) →
fade cuối 0,03s + adeclick. Wav 48 kHz mono.
Resume: raw đã có >3.000 byte thì không gọi TTS lại, wav dựng lại từ raw.

## 3. Kết quả — ĐẠT 72/72, 0 câu lỗi
- `raw/VO-074.mp3`..`raw/VO-145.mp3`: 72/72 file (tổng ~8,30 MB).
  Cộng phần 1: raw đủ 145/145.
- `vo/VO-074.wav`..`vo/VO-145.wav`: 72/72 file (tổng ~41,85 MB), không file
  tạm sót. Cộng phần 1: vo đủ 145/145, tất cả pcm_s16le 48 kHz mono.
- **Tổng duration giọng phần 2: 435,875s = 7:15,88** (chưa khoảng lặng/nhạc),
  sát ước target_cps 436,50s (lệch -0,63s). Nhịp thật toàn phần
  17,24 ký tự/s; từng câu 16,8–18,21 ký tự/s.
- **Cộng phần 1 (400,129s): tổng giọng toàn tập 836,004s = 13:56,00**
  (ước target_cps hai phần 838,02s, lệch -2,02s) — phần còn lại ~64s cho
  khoảng lặng/nhạc/show-meme để chạm ~15:00 khi ghép, đúng thiết kế Agent 2.
- Câu ngắn nhất VO-099 1,771s; dài nhất VO-144 19,829s (cảnh 63 mời bình luận).
- Tempo áp ở 67/72 câu; chạm clamp dưới 0,85 ở 3 câu (VO-076, VO-108,
  VO-109) — các câu này đọc nhanh hơn target một chút (cao nhất VO-108
  18,21 ký tự/s), không kéo chậm quá clamp để giữ tự nhiên, đúng pipeline
  phần 1/bản toàn tập. Không câu nào chạm clamp trên 1,20.
- Kiểm chứng độc lập sau khi sinh: decode toàn bộ 72 wav 0 lỗi;
  duration ffprobe khớp timing (lệch ≤0,001s); SHA-256 + bytes raw/wav khớp
  timing 144/144; trường code/scene/speaker/voice/expr/speed/pitch/gain/
  target_cps/text/tts_text/note khớp lines-voice.json 72/72.
- Loudness đo lại trên wav cuối: trung bình -19,29 LUFS (dải -20,62..-18,21),
  true peak cao nhất -3,93 dBTP — cùng hành vi limiter 0,5 như phần 1
  (trung bình -19,32); bước ghép MP3 cuối gain tổng về -14 LUFS.
  Không tự đổi pipeline để tránh lệch phần 1/phần 2.
- Chưa QC nghe bằng tai người (Agent QC sau đảm nhiệm).

## 4. Đầu ra bàn giao
- `timing-part2.json` (76.535 byte, SHA-256
  `f3d5f2933bd72fdfc96565002042b17ee7566192477811ceef1c126e25c3919d`):
  meta + 72 lines gồm scene/speaker/voice/expr/speed/pitch/gain/target_cps/
  text/tts_text/note, raw_dur_s, dur_s, target_dur_s, tempo_factor,
  chars/words, chars_per_sec, file/raw_file, bytes, sha256_raw/sha256_wav;
  errors = [].
- `build_tts_part2.py` để tái chạy/resume phần 2.
- Chưa ghép MP3 cuối theo đúng nhiệm vụ.

## 5. Duration từng câu
| Code | Cảnh | Vai | dur_s | ký tự/s | tempo |
|---|---|---|---|---|---|
| VO-074 | 34 | Lão Hạc | 5.698 | 17.2 | 0.9438 |
| VO-075 | 34 | Ông giáo | 3.485 | 17.51 | 1.0 |
| VO-076 | 34 | Lão Hạc | 7.407 | 17.55 | 0.85 |
| VO-077 | 34 | Ông giáo (dẫn) | 5.144 | 17.3 | 0.9568 |
| VO-078 | 35 | Ông giáo | 3.371 | 17.5 | 0.9308 |
| VO-079 | 35 | Lão Hạc | 8.844 | 17.3 | 0.8532 |
| VO-080 | 35 | Ông giáo (dẫn) | 8.381 | 17.3 | 0.9691 |
| VO-081 | 36 | Ông giáo (dẫn) | 10.925 | 17.3 | 0.9339 |
| VO-082 | 37 | Ông giáo (dẫn) | 8.4 | 17.5 | 0.9273 |
| VO-083 | 38 | Ông giáo (dẫn) | 8.208 | 17.3 | 0.9186 |
| VO-084 | 39 | Ông giáo (dẫn) | 6.763 | 17.3 | 0.9689 |
| VO-085 | 40 | Ông giáo | 2.315 | 17.71 | 1.0 |
| VO-086 | 40 | Lão Hạc | 5.087 | 17.3 | 0.9707 |
| VO-087 | 40 | Ông giáo | 2.686 | 17.5 | 0.905 |
| VO-088 | 40 | Lão Hạc | 6.937 | 17.3 | 0.9114 |
| VO-089 | 40 | Ông giáo (dẫn) | 6.532 | 17.3 | 0.9596 |
| VO-090 | 41 | Ông giáo (dẫn) | 7.283 | 17.3 | 0.878 |
| VO-091 | 42 | Lão Hạc | 3.029 | 17.5 | 0.9471 |
| VO-092 | 42 | Vợ ông giáo | 3.333 | 18.0 | 1.0989 |
| VO-093 | 42 | Ông giáo | 2.839 | 17.26 | 1.0 |
| VO-094 | 42 | Lão Hạc | 5.086 | 17.5 | 0.9077 |
| VO-095 | 42 | Ông giáo (dẫn) | 5.26 | 17.3 | 1.0251 |
| VO-096 | 43 | Ông giáo (dẫn) | 8.972 | 17.5 | 0.9648 |
| VO-097 | 44 | Ông giáo | 4.514 | 17.5 | 0.9004 |
| VO-098 | 44 | Lão Hạc | 7.052 | 17.3 | 0.8791 |
| VO-099 | 44 | Ông giáo | 1.771 | 17.5 | 1.0686 |
| VO-100 | 44 | Lão Hạc | 4.451 | 17.3 | 0.8866 |
| VO-101 | 44 | Ông giáo (dẫn) | 6.301 | 17.3 | 0.9697 |
| VO-102 | 45 | Lão Hạc | 3.235 | 17.0 | 0.9232 |
| VO-103 | 45 | Ông giáo | 2.457 | 17.5 | 0.8594 |
| VO-104 | 45 | Lão Hạc | 6.823 | 17.0 | 0.9594 |
| VO-105 | 45 | Ông giáo | 2.303 | 17.8 | 1.0355 |
| VO-106 | 45 | Lão Hạc | 5.47 | 17.0 | 1.1036 |
| VO-107 | 45 | Ông giáo (dẫn) | 5.176 | 17.0 | 0.8928 |
| VO-108 | 46 | Lão Hạc | 5.437 | 18.21 | 0.85 |
| VO-109 | 46 | Ông giáo | 2.56 | 17.58 | 0.85 |
| VO-110 | 46 | Lão Hạc | 5.294 | 17.0 | 0.934 |
| VO-111 | 46 | Ông giáo | 2.686 | 17.5 | 0.8659 |
| VO-112 | 46 | Ông giáo (dẫn) | 8.706 | 17.0 | 0.8723 |
| VO-113 | 47 | Lão Hạc | 7.706 | 17.0 | 0.9184 |
| VO-114 | 47 | Ông giáo | 3.595 | 17.8 | 1.0823 |
| VO-115 | 47 | Lão Hạc | 4.529 | 17.0 | 0.9189 |
| VO-116 | 47 | Ông giáo | 3.372 | 17.5 | 0.9509 |
| VO-117 | 47 | Lão Hạc | 3.53 | 17.0 | 0.9325 |
| VO-118 | 47 | Ông giáo (dẫn) | 6.706 | 17.0 | 0.9555 |
| VO-119 | 48 | Ông giáo (dẫn) | 4.412 | 17.0 | 1.0282 |
| VO-120 | 49 | Ông giáo (dẫn) | 8.235 | 17.0 | 0.9193 |
| VO-121 | 50 | Lão Hạc | 5.885 | 17.5 | 0.9696 |
| VO-122 | 50 | Binh Tư | 3.652 | 17.8 | 1.0268 |
| VO-123 | 50 | Lão Hạc | 4.4 | 17.5 | 0.9754 |
| VO-124 | 50 | Binh Tư | 4.663 | 17.8 | 1.1156 |
| VO-125 | 50 | Lão Hạc | 3.257 | 17.5 | 0.8766 |
| VO-126 | 50 | Ông giáo (dẫn) | 7.824 | 17.0 | 0.9474 |
| VO-127 | 51 | Ông giáo (dẫn) | 9.824 | 17.0 | 1.0242 |
| VO-128 | 52 | Ông giáo (dẫn) | 4.882 | 17.0 | 0.9591 |
| VO-129 | 53 | Ông giáo (dẫn) | 9.117 | 17.0 | 0.9261 |
| VO-130 | 54 | Ông giáo (dẫn) | 11.471 | 17.0 | 0.9743 |
| VO-131 | 55 | Binh Tư | 4.471 | 17.0 | 1.1912 |
| VO-132 | 55 | Ông giáo | 2.849 | 17.2 | 0.9105 |
| VO-133 | 55 | Binh Tư | 6.471 | 17.0 | 1.0287 |
| VO-134 | 55 | Ông giáo | 5.523 | 17.2 | 1.0247 |
| VO-135 | 55 | Binh Tư | 4.0 | 17.0 | 1.1334 |
| VO-136 | 55 | Ông giáo (dẫn) | 5.177 | 17.0 | 0.9587 |
| VO-137 | 56 | Ông giáo (dẫn) | 12.058 | 17.0 | 0.9151 |
| VO-138 | 57 | Ông giáo (dẫn) | 11.0 | 17.0 | 0.8755 |
| VO-139 | 58 | Ông giáo (dẫn) | 5.283 | 16.85 | 1.0 |
| VO-140 | 59 | Ông giáo (dẫn) | 5.588 | 17.0 | 0.9099 |
| VO-141 | 60 | Ông giáo (dẫn) | 9.823 | 17.0 | 0.9556 |
| VO-142 | 61 | Ông giáo (dẫn) | 10.221 | 17.22 | 1.0 |
| VO-143 | 62 | Ông giáo (dẫn) | 10.349 | 17.2 | 0.9406 |
| VO-144 | 63 | Ông giáo (dẫn) | 19.829 | 17.5 | 0.8579 |
| VO-145 | 64 | Ông giáo (dẫn, rất nhẹ) | 5.952 | 16.8 | 0.8799 |

## KẾT LUẬN AGENT 4: ĐẠT
72/72 câu VO-074..VO-145 đã sinh giọng + xử lý đúng pipeline phần 1,
tổng giọng phần 2 = 435,875s (7:15,88), cộng phần 1 = 836,004s (13:56,00)
chưa lặng/nhạc, 0 câu lỗi, timing-part2.json đầy đủ để Agent ghép/QC dùng.
