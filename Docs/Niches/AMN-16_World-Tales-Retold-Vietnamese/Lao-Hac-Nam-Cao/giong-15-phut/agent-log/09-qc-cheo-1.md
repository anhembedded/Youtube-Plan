# AGENT 9/10 — QC CHÉO 1 (QC THÊM) MP3 LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:51 Asia/Saigon.
- Phạm vi: QC chéo độc lập, **chỉ QC không sửa** (chỉ ghi log này).
  Đối chiếu log Agent 7 (`07-qc-ky-thuat.md`) + Agent 8
  (`08-qc-noi-dung.md`) với toàn bộ hồ sơ `giong-15-phut/` và log
  Agent 1–6 + `meta.json`. Đo/đếm lại bằng máy độc lập: SHA-256 toàn bộ
  file chính + 290 file raw/wav, ffprobe/decode/loudnorm MP3, parse
  lines/lines-voice/timing-part1/part2/timing.json/csv, quét nhạy cảm,
  đếm meme/CAPS/giọng ghim.
- **Giới hạn: chưa nghe bằng tai người** (như Agent 7/8 đã ghi). Kết luận
  dưới đây về tính đầy đủ/số liệu/kỹ thuật/nội dung trên giấy; hài có
  "đỉnh" và bi có "chảy nước mắt" khi nghe thật vẫn chờ owner nghe duyệt.

## 1. Tính đầy đủ 145 VO — ĐẠT 145/145 mọi lớp
| Lớp | Đo lại độc lập | Khớp log |
|---|---|---|
| `lines.json` | 145 objects, 34.311 byte, SHA-256 `4b2e5988…3144` | Agent 1 ✓ |
| `lines-voice.json` | 145 objects VO-001..VO-145 liên tục, 83.326 byte, SHA-256 `6d68c44a…63e5a` | Agent 2/8 ✓ |
| `raw/VO-*.mp3` | 145/145, 0 thiếu/thừa/rỗng (min 39.908 byte) | Agent 3 (73) + 4 (72) ✓ |
| `vo/VO-*.wav` | 145/145, 0 thiếu/thừa/rỗng, tất cả pcm_s16le 48 kHz mono, duration từng file khớp timing (lệch ≤0,002 s) | Agent 3+4 ✓ |
| SHA/bytes raw+wav | **290/290 khớp** `sha256_raw`/`sha256_wav` + bytes trong timing-part1/part2; `sha256_wav` trong timing.json khớp parts 145/145 | Agent 3/4/5 ✓ |
| `timing-part1.json` | 73 lines VO-001..073, 78.207 byte, SHA-256 `061d6d77…a74710`, errors=[], tổng giọng 400,129 s, 1.658 từ/7.264 ký tự | Agent 3 ✓ |
| `timing-part2.json` | 72 lines VO-074..145, 76.535 byte, SHA-256 `f3d5f293…19d`, errors=[], tổng giọng 435,875 s, 1.728 từ/7.515 ký tự | Agent 4 ✓ |
| `timing.json` | 145 lines, 130.131 byte, SHA-256 `70075fab…4c92` | Agent 5/6/8 ✓ |
| `timing.csv` | 145 dòng + header, 36.746 byte, SHA-256 `33ea4ff3…e949`, dur/onset khớp timing.json 145/145 | Agent 5/6 ✓ |
| `joined-voice.wav` | 87.875.560 byte, SHA-256 `6479fcba…be63`, pcm_s16le 48 kHz mono | Agent 5/6/7 ✓ |
| `Lao-Hac-giong-15-phut.mp3` | 21.970.532 byte, SHA-256 `ab7bf4d7…5298b` | Agent 6/7/8 + meta ✓ |
| `meta.json` | Mọi trường (duration/size/SHA/LUFS/TP/LRA/bitrate/tags/source) khớp đo lại | Agent 6 ✓ |

- Trường code/scene/speaker/voice/expr/speed/pitch/text/tts_text/note
  khớp nhau 145/145 giữa lines-voice ↔ timing-part1+2 ↔ timing.json
  (0 lệch); gain ↔ gain_db khớp 145/145; scene/speaker/text
  lines ↔ lines-voice khớp 145/145.
- 64 cảnh số 1–64 đủ, không thiếu/trùng + 1 đoạn `27-show-meme` ở
  VO-062 (phần tử 62/145); 3.386 từ / 14.779 ký tự (1.658+1.728 từ,
  7.264+7.515 ký tự hai phần cộng đúng tổng).

## 2. Duration ~15 phút / timing số học — ĐẠT
- MP3 ffprobe: **915,369958 s = 15:15,37**, bằng đúng joined-voice.wav
  (915,369958 s) — vượt mốc 15:00 đúng 15,37 s (~1,7%), trong dải
  "~15 phút" và trong dải nhạy Agent 1 đã nêu (14:09–15:17); Agent 5/6
  đã ghi rõ không tự cắt ép 15:00, để QC/owner quyết — nhất quán.
- Tổng giọng 836,004 s (400,129 + 435,875) + tổng gap 79,366 s
  = 915,370 s; kiểm số học timing độc lập: end−onset = dur và
  onset = end trước + gap đúng 145/145 (sai số ≤0,001 s);
  VO-145 end 914,370 + gap cuối 1,0 = 915,370. Gap counts cộng
  42+7+73+1+1+20+1 = 145. Khớp Agent 5/6/7 từng số.

## 3. Loudness / decode MP3 — ĐẠT, khớp Agent 6/7 từng số
- Đo lại loudnorm trên MP3 cuối: **I = −14,00 LUFS, TP = −1,27 dBTP,
  LRA = 2,50 LU, thresh −24,31** — khớp Agent 6, Agent 7 và meta.json.
- Codec mp3 192 kbps (stream 192000 bps), 48 kHz, stereo dual-mono,
  metadata title/artist khớp meta. **Decode toàn bộ exit 0, 0 lỗi.**
- Không kiểm lại được bằng tai: vỡ tiếng cảm nhận, phát âm, luyến láy —
  thuộc owner nghe duyệt (Agent 7 đã ghi cùng giới hạn).

## 4. Meme cắt từ cảnh 45 / show-meme 12,6 s — ĐẠT
- Note `[MEME]`: đúng **33 câu**, scene 1–27 (mỗi cảnh 1) +
  `27-show-meme` + 28–32 (mỗi cảnh 1); **0 meme cảnh 33–44 và
  0 meme cảnh 45–64** — cắt sớm hơn yêu cầu owner (45) với biên
  12 cảnh, khớp Agent 1/2/8. 33/33 là lời dẫn ông giáo
  (32 dẫn + 1 dẫn trên nhạc).
- Show-meme: VO-061 end 364,084 → VO-063 (cảnh 28) onset 376,684,
  cửa sổ đúng **12,600 s**; giọng VO-062 onset 365,284, dur 7,234 s,
  gap intro 1,20 s + tail 4,166 s; nhạc nguồn
  `../meme-cau-vang/nhac-meme-cau-vang-quay-bar.wav` tồn tại,
  SHA-256 `5a2fb6cf…4618` khớp timing.json. Khớp Agent 5/7/8.
  (Ước giọng show-meme Agent 1 ~7,4 s vs đo thật 7,234 s — chênh ước
  lượng, không phải mâu thuẫn số liệu.)

## 5. Nhạy cảm 0 — ĐẠT
- Quét lại độc lập 42 từ/cụm gốc rule 08 (cùng danh mục Agent 8 liệt kê,
  khớp nguyên từ/cụm) trên cả `text` lẫn `tts_text` 145 câu: **0 hit**.
  Khớp Agent 1/2/8.

## 6. Giọng ghim từng vai — ĐẠT, không lẫn vai
| Vai | Voice ghim | Số câu |
|---|---|---|
| Ông giáo (dẫn 63 + thoại 27 + trên nhạc 1 + rất nhẹ 1) | `avocado_v2:vd2_smoky_teacup` | 92 |
| Lão Hạc | `avocado_v2:magnus` | 43 |
| Binh Tư | `avocado_v2:hubert` | 5 |
| Vợ ông giáo | `avocado_v2:myrtle` | 3 |
| Hàng xóm | `avocado_v2:ronan` | 2 |
- Mỗi vai đúng 1 voice duy nhất 145/145, khớp Agent 2; cộng theo phần
  (phần 1: 46+23+2+2=73; phần 2: 46+20+5+1=72) khớp Agent 3/4.
- Lưu ý phạm vi: đây là kiểm gán voice trên hồ sơ; giọng nghe thật có
  đúng vai/luyến láy không vẫn cần tai người (owner).

## 7. Săn mâu thuẫn số liệu giữa các log — 1 lệch nhỏ đã biết, 0 mâu thuẫn trọng yếu
- **Lệch duy nhất tìm thấy (đã được Agent 8 tự phát hiện và ghi):**
  CAPS dải cảnh 45–64 — log Agent 2 ghi 20/44 câu, 57 từ; đếm lại độc
  lập ra **21/44 câu, 62 từ** (khớp Agent 8), chênh đúng cụm 5 từ
  "MỘT NGƯỜI NHƯ THẾ ẤY" ở VO-143 cảnh 62 mà Agent 2 liệt kê trong
  ví dụ nhưng sót khi đếm. Vẫn trong trần ≤5 từ/câu, không ảnh hưởng
  file giọng/kết luận. CAPS hai dải còn lại khớp: 01–32: 30/70 câu,
  159 từ (gồm từ đơn "Ý"), max 10; 33–44: 12/31 câu, 48 từ, max 6.
- Mọi SHA-256 xuất hiện trong log Agent 1–8 (lines, lines-voice,
  timing-part1/part2, timing.json/csv, joined, MP3, nhạc show-meme)
  đều khớp file hiện tại — không file nào bị thay sau khi log ghi.
- Mọi số duration/loudness lặp lại giữa các log (915,370 / 836,004 /
  79,366 / 400,129 / 435,875 / 15:15,37 / −14,00 LUFS / −1,27 dBTP)
  nhất quán; các số −14,11/−14,24 LUFS và −1,40 dBTP trong log Agent 6
  là bước lặp hội tụ trung gian, không phải số cuối — không mâu thuẫn.
- Ước lượng tiền kỳ (Agent 1: ~14:49–14:55; Agent 2: giọng ước 838,0 s
  vs thật 836,004 s) chênh nhỏ so với đo thật và đều được ghi là ước —
  không mâu thuẫn.
- Agent 7 (kỹ thuật ĐẠT) và Agent 8 (nội dung trên giấy ĐẠT) không bác
  nhau số nào; cả hai cùng ghi giới hạn chưa nghe tai người và cùng
  chuyển owner nghe duyệt — nhất quán với meta.json.

## KẾT LUẬN AGENT 9: ĐẠT (QC chéo 1)
Hồ sơ đầy đủ và tự nhất quán: 145/145 VO ở mọi lớp (lines/raw/wav/
timing-part1+2/timing.json/csv/meta/MP3), 290/290 SHA raw+wav khớp,
MP3 15:15,37 (915,369958 s) decode 0 lỗi, −14,00 LUFS / −1,27 dBTP /
LRA 2,50, meme 33 thẻ chỉ lời dẫn cảnh 01–32 và 0 từ cảnh 33 (cắt hẳn
trước mốc 45), show-meme đúng cửa sổ 12,6 s sau cảnh 27, quét nhạy cảm
0 hit, giọng ghim đúng 1 voice/vai 145/145. Mâu thuẫn duy nhất là lệch
đếm CAPS dải 45–64 trong log Agent 2 (20 câu/57 từ vs thật 21/62, đã
được Agent 8 ghi nhận, không ảnh hưởng sản phẩm). Không sửa file gốc
nào. Sẵn sàng chuyển Agent 10/10 + owner nghe duyệt MP3 (hài đỉnh/bi
chảy nước mắt/phát âm/luyến láy/nhạc show-meme chỉ tai người phán được).
