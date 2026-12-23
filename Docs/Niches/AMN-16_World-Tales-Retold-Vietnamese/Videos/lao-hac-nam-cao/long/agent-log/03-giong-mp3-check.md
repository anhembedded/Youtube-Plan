# AGENT 3 — Log giọng + MP3 toàn tập Lão Hạc (Nam Cao)

> Chuỗi tuần tự, Agent 3 chỉ giọng + MP3. DỪNG ghép video/nhạc/thumbnail/đăng chờ owner duyệt MP3.
> Kênh đích theo log Agent 1: YouTube Truyện Thế Giới VI (dài ngang) + TikTok Việt (dọc). EN hoãn, JA sau kèm bản Việt song song.

## 1. Đầu vào đã đọc / check chéo
- `agent-log/01-script-rule-check.md`: 64 cảnh, VO-001..VO-229, 5.418 tiếng, meme cảnh 01–32 rút 33–44 cắt hẳn từ 45, quét nhạy cảm 0. Đếm máy lại khớp: 229 VO, 5.418 tiếng, 23.529 ký tự.
- `agent-log/02-asset-canh-ngang-check.md`: hình ngang 64/64 ĐẠT (không đụng hình trong lượt này).
- `giong-toan-tap/00-Checklist-giong-toan-tap.md` + bản 5 phút đầu đã giao: hết cảnh 13, VO-001..VO-052, 302.855s, −14.14 LUFS / −1.28 dBTP, SHA-256 `d573cfb9e6914a18ccdcd892bd57dcbd0d027b863e8b60b4da73fda0be3fe9ae` (giữ nguyên, không render lại).
- Owner chốt: giữ nguyên bản dài 22–24 phút, không cắt.

## 2. Giọng ghim từng vai (cùng giọng khóa test v4, không đổi)
| Vai | Voice ID TTS (`/opt/hatch/bin/tts`, vi) | Số câu |
|---|---|---|
| Ông giáo (dẫn 148 + thoại 27, cùng giọng khác thanh điệu) | `avocado_v2:vd2_smoky_teacup` | 175 |
| Lão Hạc | `avocado_v2:magnus` (Boomy Mountain) | 44 |
| Vợ ông giáo | `avocado_v2:myrtle` (Homespun Basket) — giọng mới, chờ owner duyệt | 3 |
| Binh Tư | `avocado_v2:hubert` (Loud Gravel) — giọng mới, chờ owner duyệt | 5 |
| Hàng xóm | `avocado_v2:ronan` (Fluid Hammock) — giọng mới, chờ owner duyệt | 2 |
| Con trai lão / cậu Vàng | không thoại trong kịch bản khóa | 0 |

Thẻ biểu cảm vào TTS thật từng câu (speed/pitch/gain riêng theo 22 thẻ, xem `timing.json` từng VO), cụm meme/từ khóa viết HOA để nhấn/ngân (luyến láy), meme chỉ lời dẫn và cắt hẳn từ cảnh 45 (nhấn HOA từ 45 chỉ cụm bi). Chuẩn hóa từng dòng −18 LUFS + compressor/limiter, adeclick + fade 0.03–0.035s, khoảng lặng 0.28s cùng người / 0.38s đổi người / 0.65s đổi cảnh (0.80s từ cảnh 45) / 1.0s cuối. Script: `giong-toan-tap/build_giong_toan_tap.py` (resume từ `raw/VO-xxx.mp3`, không gọi TTS lại câu đã có).

## 3. Kết quả toàn tập (đo thật trên file cuối)
- **File:** `giong-toan-tap/Lao-Hac-giong-toan-tap.mp3` — chỉ giọng, chưa nhạc/video.
- **Duration:** **1416.037s = 23:36.0** (trong khung owner chốt 22–24 phút), 192 kbps, 48 kHz, stereo, 33.986.459 byte.
- **Loudness:** **−14.03 LUFS**, **true peak −1.01 dBTP**, LRA 2.4 LU (ffmpeg loudnorm đo trên MP3 cuối).
- **SHA-256:** `fdbfd9b1a610abee4553e8d2af6f195f8ce214868bf28ef00a7c6222a5f1a0b2`
- Chuẩn hóa: bản loudnorm linear đầu cho −14.44 LUFS / TP −3.99 (chưa đạt TP ~−1) nên chốt lại bằng gain +5.43 dB từ `joined-voice-only.wav` (−19.46 LUFS / −2.71 dBTP) + limiter 0.891 (−1 dB) + adeclick, lặp đo trên MP3 cuối; script build đã sửa khớp cách này.
- **Timing:** `giong-toan-tap/timing.csv` (229 dòng + header, SHA-256 `34d709c8826ec99dd7ba7b771c05977d7148470c4ceb0194d2ca14309bd59958`) + `timing.json` (SHA-256 `38cb6883d7bfb999b9be69b17ccbb44735afaf10ae0b1d16d18327d2ed1a2242`): từng VO có cảnh/người nói/biểu cảm/voice/speed/pitch/duration/onset/gap/chars-per-sec/text/tts_text/sha256_wav.
- VO riêng: `giong-toan-tap/vo/VO-001.wav..VO-229.wav` (48 kHz mono) + raw TTS `raw/VO-001.mp3..VO-229.mp3` ở local; Drive nhận MP3 toàn tập + 5 phút đầu + timing + checklist/log (xem mục 5).

## 4. QC máy (chưa QC nghe tai người)
| Kiểm | Kết quả |
|---|---|
| Đủ file | 229/229 VO wav + 229/229 raw mp3, phủ đủ cảnh 1–64, không file rỗng/thiếu |
| SHA từng VO | khớp 229/229 `sha256_wav` trong timing.json |
| Duration từng VO | đo lại ffprobe khớp timing (lệch ≤0.02s), min 1.099s (VO-094) / max 10.117s (VO-221), tổng giọng 1317.487s |
| Onset/gap | cộng dồn khớp tuyệt đối, tổng kế hoạch 1416.036s = duration MP3 |
| Decode | decode-scan toàn bộ 229 VO + MP3 cuối OK, không lỗi |
| Âm lượng từng dòng | mean −20.4..−17.2 dB, max −6.1..−2.7 dB — không dòng câm/quá nhỏ, không vỡ đỉnh |
| Cắt cụt / lặng dài | silencedetect −45 dB/d=1.2s trên MP3 cuối: 0 khoảng lặng >1.2s; fade đầu/cuối từng dòng chống tách-tạch |
| Đầu/giữa/cao trào/cuối (số đo) | mean/max tại 0s: −16.4/−4.3 dB; 700s: −17.1/−4.2; 1100s: −16.6/−4.3; 1400s: −17.5/−4.3 — đều đặn, không tụt |
| Nhịp đọc | 16.8–20.71 ký tự/s; nhanh nhất VO-052 (20.71, cảnh 13) + VO-046 (20.47) — owner nghe 5 phút đầu sẽ bắt được nếu quá nhanh |
| Nghe tai người / native check | **CHƯA** — owner nghe duyệt MP3 (nhất là 3 giọng mới vợ Ông giáo/Binh Tư/hàng xóm) trước khi ghép video |

## 5. Bàn giao
- Drive folder Lão Hạc (gốc `1ytZA5utvBiqur9OOCjGg-nOgW0ImXabe`): MP3 toàn tập + timing.csv/json + log này; checklist cập nhật tại chỗ; MP3 5 phút đầu giữ nguyên bản đã giao.
- GitHub chữ/log/timing hai repo `VoTaTuan/Youtube-Plan` + `anhembedded/Youtube-Plan`, thư mục `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Lao-Hac-Nam-Cao/` (`agent-log/03-giong-mp3-check.md`, `giong-toan-tap/00-Checklist-giong-toan-tap.md`, `timing.csv`, `timing.json`, `build_giong_toan_tap.py`), branch + PR + merge, không push thẳng main. Media MP3 để Drive, không đưa vào GitHub.
- Link Drive/PR cụ thể ghi trong báo cáo bàn giao Agent 3 (file này push trước khi có link PR nên không tự ghi link của chính nó).

## KẾT LUẬN: ĐẠT cổng 3 phần máy — đủ 229 VO cùng giọng khóa, MP3 toàn tập 23:36.0, −14.03 LUFS / −1.01 dBTP, timing đủ, QC máy pass. DỪNG ghép video chờ owner nghe duyệt MP3 (giọng 3 vai mới + nhịp) rồi mới qua cổng dựng.
