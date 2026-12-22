# CHECKLIST BÁM RULE — GIỌNG LÃO HẠC (Nam Cao) BẢN 15 PHÚT — Agent 10/10

> Chuỗi TUẦN TỰ 10 agent (Rule 11): mỗi agent một nhiệm vụ, check chéo agent trước,
> QC thêm 2 vòng (Agent 9 + Agent 10). Checklist này chỉ tick phần **giọng/MP3**
> đã có bằng chứng; cổng hình/test/final/đăng **chưa tick** — DỪNG ghép video
> chờ owner nghe duyệt MP3. Tick miệng = chưa tick.
> **Chưa QC nghe bằng tai người** (cả 10 agent đều QC máy/trên giấy).

## Thông tin tập
- Tác phẩm: Lão Hạc (Nam Cao), bản rút ~15 phút, 64 cảnh, 145 câu VO-001..VO-145
- Script nguồn: `05-brief-script-v3-15-phut.md` (không ghi đè)
- Kênh đích theo script/log Agent 1: YouTube Truyện Thế Giới VI (ngang) + TikTok Việt (dọc) — chưa đăng, chờ owner duyệt MP3 rồi mới ghép
- Ngôn ngữ: tiếng Việt. Không bịa tên kênh/nhà sản xuất; credits cảnh 64 chưa có tên nhà sản xuất (chờ owner)
- Rule đã đọc trong chuỗi: mục lục rule gốc + checklist mẫu + bảng nhạy cảm rule 08 + meme bổ sung v3 (log Agent 1); owner nhấn lại 2026-12-23: hài phải hài cho đỉnh, meme GenZ mạnh nửa đầu, bi chảy nước mắt cuối, cắt meme từ cảnh 45 (log Agent 6/8)
- File MP3: `Lao-Hac-giong-15-phut.mp3` — 915,369958 s = **15:15,37**, 21.970.532 byte,
  mp3 192 kbps / 48 kHz / stereo dual-mono, **−14,00 LUFS / TP −1,27 dBTP / LRA 2,50 LU**,
  SHA-256 `ab7bf4d74596ff872960511a2e2c316dee1c45e8b871b62df3d96d6d35e5298b`
  (Agent 10 đo lại độc lập 2026-12-23: ffprobe + decode exit 0 + loudnorm khớp từng số)

## Cổng 0–1 — Brief/script (check chéo đầu vào)
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | 64 cảnh (01–64 đủ, không thiếu/trùng), 145 câu, 3.386 từ / 14.779 ký tự, khóa đúng thứ tự | `agent-log/01-script-lock.md`; Agent 10 đếm lại lines-voice: 145 câu, 64 cảnh |
| [x] | Hook có tiếng giây đầu, không thẻ tiêu đề câm | VO-001 onset 0,0 s; log Agent 8 mục 2 |
| [x] | Cảnh khóa ≥3 lượt thoại còn đủ (19/19 cảnh [KHÓA], 4–6 câu/cảnh), chuỗi cao trào bi không mắt xích nào bị cắt khi rút 15 phút | log Agent 8 mục 6 |
| [x] | Quét nhạy cảm rule 08 trước khi thu giọng: **0 hit** | log Agent 1/2/8/9; Agent 10 quét lại 42 từ/cụm gốc trên text+tts_text 145 câu: 0 hit. Tu từ thay thế: "bột đắng", "lặng lẽ bước ra khỏi cuộc đời"… |
| [x] | NO-HUMOR ZONE / meme cắt từ cảnh 45 | 33 thẻ [MEME] chỉ cảnh 01–32 (mọi cảnh nửa đầu có meme), **0 meme cảnh 33–44, 0 meme cảnh 45–64** — cắt sớm hơn mốc 45 với biên 12 cảnh (log Agent 8 mục 3; Agent 10 đếm lại: 33, ≥33: 0, ≥45: 0) |
| [x] | Meme chỉ lời dẫn ông giáo, không đùa trên nỗi đau lão Hạc | 33/33 câu meme là lời dẫn (32 dẫn + 1 dẫn trên nhạc show-meme), log Agent 8/9 |
| [x] | Owner duyệt đi tiếp sinh giọng (gỡ điều kiện treo script v3 của Agent 1) | log Agent 2 đầu file: owner đã lệnh tạo MP3 |

**Kết luận cổng 0–1:** [x] ĐẠT (phần script/giọng) — hình/neo/inset thuộc khâu ghép video sau, chưa tick ở đây.

## Cổng 3 — Giọng
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | Mỗi vai một giọng ghim nhất quán 145/145, không lẫn vai | Ông giáo (dẫn 63 + thoại 27 + trên nhạc 1 + rất nhẹ 1 = 92) `avocado_v2:vd2_smoky_teacup`; Lão Hạc 43 `avocado_v2:magnus`; Binh Tư 5 `avocado_v2:hubert`; Vợ ông giáo 3 `avocado_v2:myrtle`; Hàng xóm 2 `avocado_v2:ronan` (log Agent 2/9; Agent 10 đếm lại khớp) |
| [x] | Thẻ biểu cảm/speed/pitch/gain vào TTS từng câu, dốc hài→trầm→bi đúng chiều | Dẫn: speed tb 137,5 (01–32) → 128,3 (33–44) → 126,2 (45–64); pitch 1,083 → 0,963 → 0,944; nhịp thật 18,17 → 17,40 → 17,16 ký tự/s (log Agent 8 mục 4) |
| [x] | Luyến láy nhấn cụm khóa CAPS trong tts_text, trần theo dải, cảnh 63–64 không CAPS | 01–32: 30/70 câu 159 từ; 33–44: 12/31, 48 từ; 45–64: 21/44, 62 từ, max 5/câu (log Agent 8; lệch đếm nhỏ của log Agent 2 đã ghi nhận ở log Agent 8/9, không ảnh hưởng sản phẩm) |
| [x] | Đo duration thật từng VO, onset/gap khóa theo timing | `timing.json` 145 lines SHA-256 `70075fabb77eb038485311bd9a6750a3260e37293772e30b982e45247f644c92`; `timing.csv` 145 dòng SHA-256 `33ea4ff3b04c3e21508057cc393deaab2a3fd0d2ed66039dd00c5833cf31e949`; giọng 836,004 s + gap 79,366 s = 915,370 s (log Agent 5/9) |
| [x] | Sinh giọng đủ 2 phần, 0 câu lỗi | Phần 1: 73/73 VO-001..073, 400,129 s (log Agent 3); phần 2: 72/72 VO-074..145, 435,875 s (log Agent 4); 290/290 SHA raw+wav khớp timing (log Agent 9) |
| [x] | Show-meme sau cảnh 27 đúng cửa sổ 12,6 s, nhạc tắt khi vào cảnh 28 | VO-062, cửa sổ 364,084–376,684 s, giọng 365,284–372,518 s (7,234 s), nhạc mở 1,20 s + kết 4,166 s (log Agent 5/7/8/9) |
| [x] | Nối sạch, không lặng bất thường, đầu/cuối không cắt cụt | log Agent 5 (khớp nguồn ≤1 LSB, lặng RMS=0) + Agent 7 mục 3/6 (tiếng đầu 0,04 s, tiếng cuối kết 914,34 s + đuôi lặng 1,02 s) |
| [ ] | Mẫu tất cả vai / MP3 owner nghe duyệt | **CHƯA — owner nghe MP3 này rồi duyệt; hài có "đỉnh", bi có "chảy nước mắt", phát âm/luyến láy/nhạc show-meme chỉ tai người phán được** |
| [ ] | QC nghe bằng tai người | **CHƯA — cả chuỗi mới QC máy/trên giấy, ghi rõ ở mọi log QC** |

**Kết luận cổng 3:** [x] ĐẠT phần máy / [ ] owner duyệt — **DỪNG ghép video chờ owner nghe duyệt MP3.**

## Cổng 5 — QC độc lập (≥2 vòng + 2 QC chéo thêm)
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | QC kỹ thuật độc lập (Agent 7): decode 0 lỗi, loudness, lặng, onset, đầu/cuối | `agent-log/07-qc-ky-thuat.md` ĐẠT |
| [x] | QC nội dung độc lập (Agent 8): verbatim script 145/145, meme theo dải, biểu cảm, cảnh khóa, nhạy cảm 0 | `agent-log/08-qc-noi-dung.md` ĐẠT (trên giấy) |
| [x] | QC chéo 1 (Agent 9): đầy đủ 145 VO mọi lớp, SHA toàn hồ sơ, săn mâu thuẫn log 1–8 | `agent-log/09-qc-cheo-1.md` ĐẠT; 1 lệch đếm CAPS nhỏ đã biết, 0 mâu thuẫn trọng yếu |
| [x] | QC chéo 2 + đóng gói (Agent 10): đo lại độc lập MP3 | `agent-log/10-qc-cheo-2-dong-goi.md`: duration 915,369958 s, decode exit 0, −14,00 LUFS / −1,27 dBTP / LRA 2,50, SHA khớp meta, meme 33 / ≥45: 0, nhạy cảm 0 |
| [x] | Loudness ~−14 LUFS, TP ≤−1 dBTP, decode-scan toàn file | −14,00 LUFS / −1,27 dBTP, decode exit 0 (Agent 6/7/9/10 đo khớp) |
| [x] | Ghi rõ phần chưa kiểm được | Chưa tai người (hài đỉnh/bi chảy nước mắt/phát âm/luyến láy/nhạc át giọng); 18 ảnh meme/hình thuộc khâu video, không kiểm từ MP3 |

**Kết luận cổng 5:** [x] ĐẠT phần máy/trên giấy — chưa thay được owner nghe duyệt.

## Cổng 2/4/6 — Hình/test/final/đăng: CHƯA LÀM, KHÔNG TICK
| Tick | Mục | Trạng thái |
|---|---|---|
| [ ] | Neo/inset/ảnh cảnh ngang+dọc ghép theo timing này | Chờ owner duyệt MP3 mới ghép video |
| [ ] | Test ~30 s ngang+dọc, phụ đề karaoke vùng trên, nhạc nền toàn tập 10–15% | Chưa làm (MP3 này chỉ giọng + nhạc show-meme VO-062, chưa nhạc nền toàn tập) |
| [ ] | Final 1920×1080 / 1080×1920, thumbnail, setup đăng, credits, owner duyệt đăng | Chưa làm, không đăng gì ở bước này |
| [x] | Đóng gói MP3+timing+checklist/log lên Drive, chữ/log/timing/checklist lên GitHub (media không đưa GitHub), nhánh trực tiếp từng repo + PR merge, không push main | Xem mục Đóng gói trong `agent-log/10-qc-cheo-2-dong-goi.md` |

## Vi phạm/ngoại lệ phát sinh
- Lệch đếm CAPS dải 45–64 trong log Agent 2 (20 câu/57 từ vs thật 21/62): đã ghi nhận ở log Agent 8/9, trong trần ≤5 từ/câu, không sửa file giọng, không ảnh hưởng kết luận.
- Duration 15:15,37 vượt mốc 15:00 đúng 15,37 s (~1,7%), trong dải "~15 phút" và dải nhạy Agent 1 (14:09–15:17); không tự cắt ép nhịp — owner nghe rồi quyết nếu cần rút.
- Hai điểm owner nghe phán (log Agent 8): (1) meme thẻ đa số 3/5 có diễn đủ "đỉnh" không; (2) 17 câu dẫn bi đồng nhất 126/0,94 có phẳng/buồn ngủ không.

**Kết luận Agent 10/10:** MP3 ĐẠT QC máy/trên giấy qua 4 vòng QC độc lập/chéo (Agent 7–10).
**DỪNG ghép video/nhạc nền/thumbnail/đăng — chờ owner nghe duyệt MP3.**
