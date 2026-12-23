# Agent 3/10 — Timeline ghép test ngang+dọc + phụ đề karaoke Lão Hạc bản 15 phút

- Ngày: 2026-12-23 (Asia/Saigon)
- Phạm vi: lập timeline + ASS; **không ghép video, không sửa ảnh/giọng, không đăng**.
- Kết luận: **PASS cho ghép test** ngang 1280×720 + dọc 720×1280 (65 khối liên tục 0→915,370s, phụ đề karaoke vùng trên màu theo người nói). Chưa phải gói final — giữ nguyên 3 blocker của agent 2 + giới hạn karaoke theo từ ở mục 5.

## Tài liệu đã đọc (đọc-trước-khi-làm)

1. `~/workspace/custom-skills/narrated_story_video_production/SKILL.md` + `references/qc-and-packaging.md` — khóa hình/sub/karaoke theo duration giọng đo thật, màu phụ đề cố định theo tên người nói (ASS lưu ABGR), phụ đề vùng trên dưới header nền tối, cue kết thúc sớm tránh 2 lớp, inset khóa đúng dòng thoại, dọc thiết kế lại không cắt ngang, agent tuần tự check chéo.
2. `agent-log/01-script-check.md` (agent 1 PASS) + `agent-log/02-asset-check.md` (agent 2 FAIL final/PASS test).
3. `giong-15-phut/timing.json` (SHA-256 `70075fabb77eb038485311bd9a6750a3260e37293772e30b982e45247f644c92`) + `lines.json` (`4b2e59886be58037fe954c8ee1e1f23a59d6f3aa8d119af2f0193bcbd7773144`) + `meta.json`.
4. `03-bo-cuc-chuan-safe-zone.md` (bố cục test v4 owner đã ok) + `build_test_v4.py` (chuẩn ASS/màu test v4) + checklist inset/meme.

## Check chéo agent 1–2

- Agent 1 khớp và đã áp: 64 cảnh + 1 show = **65 khối**; show khóa **364,084–376,684s** (cuối giọng cảnh 27, không phải onset giọng show 365,284 — 1,2s nhạc mở thuộc khối show); meme cắt từ cảnh 33, đặc biệt 45–64; tổng 915,370s.
- Agent 2 khớp và đã áp: chỉ dùng `SC*.jpg`, `canh-*-doc-1080x1920.jpg`, `inset/raw/*.jpg`, badge PNG, show phép thuật; loại contact sheet/bảng inset/thẻ `hinh-doc-1080x1920/*`/`media-generation-*`/show quay-bar/preview; inset dọc overlay bản raw (không thẻ card); cảnh dọc 35 + show ngang 720p + thiếu thumbnail ghi thành blocker final trong timeline, không chặn test.
- Tự kiểm máy thêm: `lines.json` ↔ `timing.json` 145/145 dòng khớp scene/speaker/text, 0 lệch.

## Sản phẩm (trong `video-15-phut/`)

| File | Nội dung | SHA-256 |
|---|---|---|
| `timeline.json` (994.584 byte) | 65 khối + cue phụ đề 2 hướng + layout/màu/check/blocker | `0326e1d67b97cdaedd7346947c48fa511aa9c18c7e9c3c984071f1a209649c8f` |
| `phu-de-ngang.ass` | PlayRes 1280×720, 272 cue + header | `4992b0bf0bc5b53693dab9fd9921a8228fd90ec8ed1a2c4d07308cb6f177b5e5` |
| `phu-de-doc.ass` | PlayRes 720×1280, 428 cue + header | `f8d40dac92950762ab6b9b8f52485475aac4f8c4d417b03d19e9ea129395695c` |
| `build-timeline.py` | script sinh lại toàn bộ (có assert kiểm tra) | `cbd574e90bdc7ae05c70ede987a2499cf237d69e25880ffc8890a2dcd1314612` |

## 1. Timeline 65 khối — PASS

- Thứ tự SC01→SC27 → **SHOW-MEME 364,084–376,684 (12,600s)** → SC28→SC64; khối liên tục không hở/chồng (assert máy), đầu 0,000 cuối 915,370s. Mốc khối = onset dòng đầu cảnh → onset cảnh kế (giữ hình qua khoảng lặng đổi cảnh); riêng SC27 kết thúc 364,084 và SC64 gồm 1,0s đuôi credits.
- Mỗi khối có: start/end/dur, mã VO, người nói, asset ngang+dọc (đường dẫn tương đối từ `video-15-phut/`), zoom một chiều 3,2% (cảnh ≥45 giảm 2,2% đoạn bi, luân phiên in/out), `render_dur_s` + `xfade_to_next`.
- Chuyển cảnh: xfade 0,30s **kết thúc đúng mốc start khối mới** (nằm trong khoảng lặng 0,65/0,80s, hình ổn định khi giọng vào); show hard-cut cả 2 đầu để không ăn nhạc mở/kết. Ba chain xfade: SC01–SC27, SHOW riêng, SC28–SC64; tổng sau ghép vẫn 915,370s.
- Âm thanh: 1 MP3 giọng `../giong-15-phut/Lao-Hac-giong-15-phut.mp3` (nhạc show đã duck sẵn trong MP3) — **tắt tiếng clip show khi ghép** để không nhân đôi; chưa nhạc nền toàn tập.
- Khối dài nhất: SC50 32,381s / SC47 32,138s / SC55 31,190s / SC34 28,988s / SC45 28,166s — agent ghép giữ zoom+inset theo timeline, không kéo lặp hình; QC sau soi riêng các khối này (nhịp tĩnh dài).
- Layout test theo safe-zone: ngang header y0–52 / phụ đề 60–164 / card ảnh x40–1240,y176–680 / đáy 680–720 trống; dọc header 24–84 / phụ đề 92–252 (lề phải 118 né rail) / card x36–612,y264–1008 / đáy 1020–1280 trống. Final nhân 1,5 (1920×1080 / 1080×1920), render từ asset gốc không upscale bản test.

## 2. Inset/badge khóa theo dòng thoại — PASS (23 overlay)

- 13 inset IN01–IN13 dùng 17 lượt, mỗi lượt khóa onset→end đúng dòng minh họa (vd IN01 hai suất cơm ở VO-006 cảnh 05; IN10 trao túi VO-104/VO-108; IN11 gói khăn kín VO-126/VO-127 chỉ hàm ý; IN13 ký ức VO-144 giới hạn 8s đầu vì dòng CTA dài 19,8s). Vị trí: ngang góc dưới-phải card, dọc góc dưới-trái card, không che mặt/band phụ đề.
- 4 badge meme dùng 6 lượt, chỉ cảnh 01/04/05/13 (cắt hẳn từ 45 — kiểm máy `badge_scenes_ge_45 = []`); cảnh 04 hai badge chia đôi dòng VO-004 theo mạch hộ khẩu→vibe; badge đặt góc đối diện inset để không chồng.
- 18 meme chỉ nằm trong clip show (đã cháy sẵn), không overlay lại từng cảnh tránh trùng/che hình.

## 3. Phụ đề karaoke vùng trên, màu theo người nói — PASS test

- Chia cue theo bề rộng chữ đo bằng NotoSans-Bold thật, tối đa 2 dòng/cue, trần 68 ký tự/cue ngang — 40 dọc, ưu tiên đứt câu, cue cụt được gộp/cân lại: ngang 272 cue (1,143–4,901s, trung vị 3,178s, dòng rộng nhất 1157/1160px); dọc 428 cue (0,773–2,922s, trung vị 2,050s, 539/540px). Cue nằm trọn trong onset–end dòng VO, không chồng; cue trong cùng dòng kết thúc sớm 0,02s tránh 2 lớp phụ đề; ghép lại toàn bộ cue khớp nguyên văn 145 dòng (assert máy).
- Style: alignment 8 (trên-giữa), MarginV ngang 62 / dọc 100 (dọc MarginR 118 né rail phải), BorderStyle 3 nền tối, font Noto Sans Bold 38 ngang / 40 dọc, header "LÃO HẠC — NAM CAO" góc trái trên — giữ chuẩn test v4 owner đã ok, không chữ ở đáy.
- Màu cố định theo tên (Primary = đã hát, Secondary = trắng chưa hát; đã kiểm chuyển đổi RGB→ASS ABGR): Ông giáo (dẫn, gồm trên nhạc/rất nhẹ) vàng `#FFD54F`, Lão Hạc xanh nhạt `#7FDBFF` (2 màu giữ từ test v4), Ông giáo xanh lá `#8CE99A`, Vợ ông giáo hồng `#FF8FAB`, Binh Tư cam `#FFA94D`, Hàng xóm tím nhạt `#C5A3FF`.
- QC trực quan: burn thử ASS bằng ffmpeg/libass lên khung nền tối ở 3s/45s/368s (show)/622s cả 2 hướng — chữ đủ dấu, karaoke đổi màu đúng tiến trình, hộp nền tối rõ, phụ đề nằm vùng trên không tràn mép/rail, header không đè phụ đề. Chưa QC trên khung hình cảnh thật (thuộc agent ghép/QC).

## 4. Giới hạn phải nói rõ

- **Karaoke theo từ là ước lượng** tỉ lệ độ dài từ + thưởng ngắt câu trong duration dòng đo thật — `timing.json` không có word onset đo thật nên không thể khóa từng từ theo onset thật ở bước này. Đủ cho test; nếu QC thấy lệch nhịp từ rõ, final cần forced-alignment rồi sinh lại ASS bằng `build-timeline.py` (đổi nguồn word timing).
- WrapStyle 2 không tự xuống dòng: máy ghép bắt buộc có font **Noto Sans** (thay font rộng hơn có thể tràn dòng đã đo).

## 5. Blocker final (không chặn ghép test, bàn giao tiếp)

1. Thiếu thumbnail ngang + bìa dọc (agent 2) — chặn đóng gói/đăng.
2. `canh-doc-64/canh-35-doc-1080x1920.jpg` chữ giả thư pháp cháy trong tranh — sửa trước final dọc.
3. Show meme ngang 1280×720 — render lại 1920×1080 trước final ngang.
4. Chưa nhạc nền toàn tập; chưa QC nghe tai người; trạng thái duyệt script/MP3 của owner cần xác nhận chính thức (ghi chú agent 1).
5. Credits cảnh 64: nền trống sẵn; chữ credits 2 cột + tên giọng tổng hợp thật do agent ghép/owner chốt, agent 3 không tự bịa tên.

**Kết luận: PASS ghép test** — agent 4/10 ghép ngang+dọc theo `timeline.json` + 2 file ASS, encode H.264 High/yuv420p/tv-range/faststart 30fps, kiểm duration stream tiếng sau mux đúng 915,370s.
