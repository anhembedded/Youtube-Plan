# CHECKLIST BÁM RULE — GIỌNG LÃO HẠC (Nam Cao) — Cổng 3

> Agent 3/10 chuỗi tuần tự. Chỉ giọng + MP3, DỪNG ghép video/nhạc/thumbnail/đăng chờ owner duyệt MP3.
> Kênh đích: YouTube Truyện Thế Giới VI (bản dài ngang) + TikTok Việt (dọc) — theo log Agent 1.
> Owner chốt 2026-12-23: giữ nguyên bản dài 22–24 phút, không cắt; ưu tiên MP3 ~5 phút đầu nghe trước.

## Ưu tiên owner: MP3 5 phút đầu (giao trước)
- File: `Lao-Hac-giong-5-phut-dau.mp3` — cắt tại ranh giới cảnh trọn vẹn gần 5:00 nhất: **hết cảnh 13, VO-001..VO-052 (52 câu)**
- Duration đo thật: **302.855s = 5:02.9**; loudness **−14.14 LUFS**, true peak **−1.28 dBTP**, LRA 2.30 LU (đo ffmpeg loudnorm trên file MP3 cuối)
- 192 kbps, 48 kHz, stereo; decode-scan OK; SHA-256 `d573cfb9e6914a18ccdcd892bd57dcbd0d027b863e8b60b4da73fda0be3fe9ae`
- Vai nghe được trong 5 phút đầu: Ông giáo dẫn 34 câu, lão Hạc 9, Ông giáo thoại 7, vợ Ông giáo 2. Binh Tư/hàng xóm chưa xuất hiện (cảnh 26/50/55).

## Giọng ghim từng vai (tên/model thực tế, không bịa)
| Vai | Voice ID TTS (`/opt/hatch/bin/tts`, language vi) | Tên giọng | Nguồn khóa |
|---|---|---|---|
| Ông giáo (dẫn + thoại, cùng giọng khác thanh điệu) | `avocado_v2:vd2_smoky_teacup` | vd2_smoky_teacup | đúng hệ test v4 đã duyệt |
| Lão Hạc | `avocado_v2:magnus` | Boomy Mountain | đúng hệ test v4 đã duyệt |
| Vợ ông giáo | `avocado_v2:myrtle` | Homespun Basket (F, kindly/thin) | vai chưa có mẫu — chọn từ `tts voices`, chờ owner nghe duyệt |
| Binh Tư | `avocado_v2:hubert` | Loud Gravel (M, raspy) | vai chưa có mẫu — chờ owner nghe duyệt |
| Hàng xóm | `avocado_v2:ronan` | Fluid Hammock (M, casual) | vai chưa có mẫu — chờ owner nghe duyệt |
| Con trai lão | — | không thoại trong kịch bản khóa | không bịa thoại |

## Cổng 0–2 (check chéo đầu vào)
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | Đọc log Agent 1 (64 cảnh, VO-001..VO-229, 5.418 tiếng, meme 01–32 cắt từ 45, quét nhạy cảm 0) | `agent-log/01-script-rule-check.md`; đếm máy lại: 229 VO, 5.418 tiếng, 23.529 ký tự, 0 dòng thiếu người nói/biểu cảm |
| [x] | Đọc log Agent 2 hình ngang 64/64 ĐẠT | `agent-log/02-asset-canh-ngang-check.md` |
| [x] | Đọc quy trình sản xuất + checklist mẫu + test v4 meta | `narrated_story_video_production/SKILL.md`, `Checklist-bam-rule-mau.md`, `test-v4-meta.json` (30.896s, Ông giáo vd2_smoky_teacup, lão Hạc magnus) |
| [x] | Không bịa tên kênh/nhà sản xuất; credits ghi giọng thật ở trên, tên nhà sản xuất để trống chờ owner | log Agent 1 mục 2 |

## Cổng 3 — Giọng
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | Mỗi nhân vật một giọng ghim nhất quán toàn tập | bảng giọng trên; `timing.json` từng VO ghi voice/speed/pitch |
| [x] | Thẻ biểu cảm/cường độ vào TTS thật từng câu (speed/pitch/gain riêng theo 22 thẻ biểu cảm, không một tốc độ cố định) | `build_giong_toan_tap.py` bảng EXPR; ví dụ hook 142/1.14, meme 140/1.12, trầm 128/0.96, trang trọng 126/0.94, lão ấm 138/0.92, lão nghẹn 126/0.86 |
| [x] | Luyến láy nhấn/ngân từ khóa: cụm meme/từ khóa viết HOA vào TTS (như `*...*`→CAPS của test v4), dấu …/,/! giữ ngắt nghỉ | cột `tts_text` trong `timing.json` |
| [x] | Meme GenZ chỉ lời dẫn cảnh 01–32, rút 33–44, cắt hẳn từ 45; đoạn bi trầm thật, không nhấn meme | nguyên văn VO list Agent 1; nhấn HOA từ cảnh 45 chỉ cụm bi (lời hứa/mảnh vườn/tiền của con…) |
| [x] | Không phẳng/gây ngủ, không kéo chậm cả câu/rung giả: tempo chỉnh nhẹ về nhịp test v4 (hài ~18.5, bi ~17–17.5 ký tự/s), clamp 0.85–1.20 | `chars_per_sec` từng VO trong timing |
| [x] | Chuẩn hóa âm lượng từng dòng −18 LUFS (thì thầm rõ, hô không vỡ: compressor + limiter 0.5) | pipeline như `build_test_v4.py` |
| [x] | Nối sạch không tách-tạch: adeclick + fade in/out 0.03–0.035s từng dòng, khoảng lặng 0.28s cùng người / 0.38s đổi người / 0.65s đổi cảnh (0.80s từ cảnh 45) | `build_giong_toan_tap.py` |
| [x] | Đo duration thật từng VO + onset tích lũy | `timing.csv` + `timing.json` (229 dòng: VO/cảnh/người nói/duration/onset) |
| [ ] | Mẫu tất cả vai owner duyệt | **CHƯA — owner nghe MP3 5 phút đầu + toàn tập rồi duyệt; vợ Ông giáo/Binh Tư/hàng xóm là giọng mới chọn** |
| [ ] | QC nghe bằng tai người | **CHƯA — ghi rõ: mới QC máy, owner nghe duyệt** |

## QC máy MP3 5 phút đầu
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | Đủ 52/52 VO cảnh 01–13, không file rỗng/cắt cụt | `vo/VO-001.wav..VO-052.wav`, duration từng VO trong timing |
| [x] | Decode-scan toàn file | ffmpeg decode OK, không lỗi |
| [x] | Loudness/TP đo thật trên file cuối | −14.14 LUFS / −1.28 dBTP / LRA 2.30 |
| [x] | Kiểm đầu/giữa/cuối đoạn 5 phút bằng số đo (onset VO-001=0s, VO-052 hết cảnh 13 tại 302.855s) | timing.json |
| [ ] | Nghe tai người đầu/giữa/cao trào/cuối | chờ owner |

**Kết luận cổng 3 (bản 5 phút):** ĐẠT phần máy, DỪNG chờ owner nghe duyệt giọng/nhịp trước khi ghép video. Toàn tập: xem log Agent 3 `agent-log/03-giong-mp3-check.md`.

## Toàn tập 229 VO (Agent 3 hoàn thiện, tiếp nối bản 5 phút đầu)
- File: `Lao-Hac-giong-toan-tap.mp3` — chỉ giọng, chưa nhạc/video; **1416.037s = 23:36.0** (khung owner chốt 22–24 phút), 192 kbps, 48 kHz, stereo, 33.986.459 byte
- Loudness đo trên MP3 cuối: **−14.03 LUFS**, **true peak −1.01 dBTP**, LRA 2.4 LU; SHA-256 `fdbfd9b1a610abee4553e8d2af6f195f8ce214868bf28ef00a7c6222a5f1a0b2`
- Chuẩn hóa chốt: gain +5.43 dB từ joined (−19.46 LUFS/−2.71 dBTP) + limiter −1 dB + adeclick (bản loudnorm linear −14.44/−3.99 đã bỏ vì TP chưa đạt ~−1); script `build_giong_toan_tap.py` đã sửa khớp
- Phân vai: Ông giáo 175 câu (dẫn 148 + thoại 27), lão Hạc 44, Binh Tư 5, vợ Ông giáo 3, hàng xóm 2 — cùng giọng khóa ở bảng trên, không đổi giọng giữa tập
- Timing: `timing.csv` 229 dòng + `timing.json` (duration/onset/gap/voice/speed/pitch/sha256 từng VO)

## QC máy toàn tập
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | Đủ 229/229 VO + raw, phủ cảnh 1–64, không rỗng/cắt cụt | đếm máy + SHA khớp 229/229 timing.json |
| [x] | Duration từng VO đo lại khớp timing, onset cộng dồn = 1416.036s | ffprobe 229 file, min 1.099s/max 10.117s |
| [x] | Decode-scan 229 VO + MP3 cuối | ffmpeg decode OK toàn bộ |
| [x] | Không dòng câm/vỡ, không lặng dài | mean −20.4..−17.2 dB, max −6.1..−2.7 dB; silencedetect >1.2s: 0 |
| [x] | Đầu/giữa/cao trào/cuối đều âm lượng | mean −16.4/−17.1/−16.6/−17.5 dB tại 0/700/1100/1400s |
| [x] | Loudness/TP đạt ~−14/~−1 | −14.03 LUFS / −1.01 dBTP trên file cuối |
| [ ] | Owner nghe duyệt MP3 toàn tập + 3 giọng mới | **CHƯA — DỪNG ghép video chờ owner duyệt** |
| [ ] | QC nghe bằng tai người | **CHƯA — mới QC máy** |

**Kết luận cổng 3 (toàn tập):** ĐẠT phần máy, DỪNG chờ owner nghe duyệt MP3 trước khi ghép video/nhạc/thumbnail/đăng. Log chi tiết: `agent-log/03-giong-mp3-check.md`.
