# Agent 2/10 — Kiểm asset ảnh tĩnh Lão Hạc bản 15 phút

- Ngày kiểm tra: 2026-12-23 (Asia/Saigon)
- Phạm vi: chỉ kiểm asset + ghi log; **không sửa/tạo ảnh, không ghép, không đăng**.
- Kết luận tổng: **FAIL (chưa đủ gói final)** — bộ cảnh ngang/dọc + inset raw + meme/show dọc đủ để ghép test, nhưng còn 3 điểm chặn final ở mục 6: chưa có thumbnail ngang+dọc, cảnh dọc 35 có chữ giả thư pháp cháy trong tranh, show meme ngang mới 1280×720 (chưa phải bản final 1920×1080). Ngoài 3 điểm đó, các mục đếm/kích thước/anchor-card/trùng file đều PASS.

## Tài liệu đã đọc

1. `~/workspace/custom-skills/narrated_story_video_production/SKILL.md` — ảnh cảnh riêng từng cảnh, full-frame ≥ khung final, không contact-sheet/anchor-sheet trong final, inset vẽ riêng không crop/anchor, dọc thiết kế lại full-frame không card/cắt ngang, thumbnail riêng từng hướng mặt lớn + 1 dòng tò mò, agent tuần tự check chéo.
2. `workspace/your_files/Lao-Hac/video-15-phut/agent-log/01-script-check.md` (agent 1: PASS script, 64 cảnh + 1 show = 65 khối hình, cửa sổ show 364,084–376,684s, meme cắt từ cảnh 33/45).
3. Checklist sẵn có: `canh-doc-64/00-Checklist-64-canh-doc.md`, `inset/00-Checklist-inset.md`, `meme-cau-vang/00-Checklist-meme-cau-vang.md`; gợi ý thumbnail trong `01/02-brief-script*.md` mục A6 (chờ owner chốt).

## 1. Cảnh ngang `canh-ngang-64/` SC01–64 — PASS

- Đếm máy: **64 file `SC01…SC64`, số 01→64 liên tục, không thiếu/trùng số**; cả 64 đúng **2560×1440** JPG (≥1920×1080 final, đủ biên zoom chậm), decode/verify 64/64 OK, SHA-256 không trùng cặp nào (không file lặp), dung lượng 969.145–1.988.986 byte/file.
- Trực quan contact sheet `00-contact-sheet-64-canh-ngang.jpg` (3840×2400, chỉ là bảng duyệt — nhãn SC nằm ngoài từng ô, **không dùng làm nguồn ghép**): 64 ô đều là tranh cảnh full-bleed riêng từng cảnh, **không anchor card, không nhãn pill, không chữ cháy** trong tranh; SC64 là nền credits trống đúng thiết kế. Tranh treo tường SC46 xem riêng ở cỡ thật: tranh phong cảnh, không chữ.
- Lưu ý cho agent ghép: thư mục còn lẫn ~64 file `media-generation-*.webp` + `.json` nguồn sinh — chỉ lấy đúng 64 file `SC*.jpg`, không quét cả thư mục.

## 2. Cảnh dọc `canh-doc-64/` 01–64 — PASS về số/kích thước, 1 lỗi chữ (mục 6)

- Đếm máy: **64 file `canh-01…64-doc-1080x1920.jpg`, liên tục 01→64**, cả 64 đúng **1080×1920**, verify 64/64 OK, không trùng SHA-256, 426.919–1.044.989 byte/file.
- Trực quan contact sheet `00-contact-sheet-64-canh.jpg` (2160×4064, bảng duyệt, nhãn tên file ngoài ô): 64 cảnh dọc là tranh full-frame riêng, **không phải anchor card dán thẻ, không cắt từ bản ngang** (bố cục dọc khác ngang, vd cảnh 01/15/22/62), không nhãn/badge cháy trong tranh; cảnh 64 nền trống chờ credits.
- **Lỗi chữ cháy lạ: `canh-35-doc-1080x1920.jpg`** — cuộn tranh treo tường phía trên giữa khung có cột nét giả thư pháp rõ ở cỡ thật (checklist cũ ghi "nét giả thư pháp nhỏ", kiểm lại thấy không nhỏ). Đây là chữ lạ cháy trong tranh, phải sửa/tạo lại hoặc che nghệ thuật trước final dọc. Cảnh 07 xem riêng: sạch, không chữ (vệt trên tường là loang vôi). Các cảnh còn lại trên contact sheet không thấy chữ đọc được/watermark.
- Lưu ý safe-zone đã ghi trong checklist dọc (chân chạm đáy 22% cảnh 13–16/63, mặt phụ gần rail 07/42/44, cảnh 54 cửa mở rộng hơn "hé", 61 bút hơi giống bút máy) — không chặn ghép test, agent ghép/QC sau đối chiếu khi đặt phụ đề/inset.
- Thư mục cũng lẫn file `media-generation-*.webp/.json` + `fix/` — chỉ lấy đúng 64 file `canh-*-doc-1080x1920.jpg`.

## 3. Meme + show meme ngang/dọc — PASS test, show ngang chưa final

- **18 meme** `meme-cau-vang/01…18-*.jpg`: đủ 18, không trùng hash; kích thước 1200×1310 (3), 1200×1370 (3), 1200×1350 (4), 1280×1240 (8) — đủ nét cho thẻ show/inset. Ánh xạ cảnh 04–27 (nửa đầu hài), khớp agent 1: không meme từ cảnh 33, đặc biệt 45–64. Chữ pill meme là typography chủ ý, đủ dấu, không đè mặt (xem khung QC show).
- **Show dọc** `show-meme-cau-vang-phep-thuat-doc-1080x1920.mp4`: ffprobe **1080×1920, 30fps, H.264, 12,600s**, AAC, 21.775.613 byte, SHA-256 `74043b0173e9e1da0b83600898642d544984278e585da1bfb785c1e84c82b47b` (khớp checklist). Khung QC: thẻ lệch trái né rail phải, đáy trống né caption, chữ meme đọc rõ — PASS.
- **Show ngang** `show-meme-cau-vang-phep-thuat.mp4`: ffprobe **1280×720**, 30fps, H.264, **12,600s** (đúng cửa sổ show agent 1 bàn giao), SHA-256 `3ac287777b3ae1961b8900805cb3ff6fe6650817e0ad84f7a5e70a1bb4a7132f`. Đủ cho test 720p, nhưng **chưa đạt final 1920×1080** — ghép final ngang sẽ phải upscale 1,5× (mềm). Cần render lại show ngang 1920×1080 từ 18 meme gốc trước final. Bản `show-meme-cau-vang-quay-bar.mp4` (1280×720, 11,7s) và `preview-*.mp4` (7,74s) là bản cũ/preview, không dùng.
- Khi ghép: khối show bắt đầu **364,084s** theo agent 1 (không phải onset giọng 365,284s).

## 4. Inset + badge — PASS (raw), cấm dùng bản card dọc/bảng duyệt

- **Inset raw ngang** `inset/raw/01…13-*.jpg`: đủ **13/13**, cả 13 đúng **1920×1080**, không trùng hash. Xem 3 bảng duyệt `inset/01/02/03-*.jpg`: IN01–IN13 đúng vật phẩm theo checklist (hai suất cơm c05, túi tiền+giấy vườn c08/24, cháo chia đôi c21, tiền vơi 3 khung c22, đèn tính tiền c28, dây trống c32, bát trống c33/58, hai túi riêng c40, xin lửa c42, trao túi c45/46, gói khăn kín c50/51 chỉ hàm ý, hòm gỗ c59, ký ức c63); giấy vườn để trống, **không chữ/số/watermark trong tranh inset**. Bảng duyệt có nhãn pill dưới từng ô — chỉ để duyệt, **không cắt bảng làm inset**.
- **Inset dọc** `hinh-doc-1080x1920/inset/01…13-*-doc.jpg`: đủ 13, đúng 1080×1920, tên khớp 1-1 với raw — **nhưng là thẻ card**: header "LÃO HẠC — NAM CAO / INSET 01/13", tranh ngang đặt giữa nền mờ + nhãn pill «Hai suất cơm» kèm mã cảnh 05 cháy trong file (kiểm trực quan file 01). **Không dùng các file này làm hình/inset trong video dọc** (vi phạm full-frame/không card/không chữ cháy); khi ghép dọc phải overlay inset raw 1920×1080 (hoặc bản dọc vẽ riêng nếu owner yêu cầu) lên cảnh dọc, né rail phải/caption đáy. Tương tự `hinh-doc-1080x1920/neo-*` là thẻ duyệt neo, không phải nguồn cảnh.
- **Badge** `inset/badge/badge-01…04-*.png`: đủ 4, RGBA nền trong suốt thật (alpha 0–255), cao 118px, rộng 640/865/1069/1385px; chỉ dùng cảnh 01–13 theo checklist, cắt hẳn từ 45 — khớp khóa meme agent 1.

## 5. Thumbnail — THIẾU (chưa có)

- Tìm toàn bộ `workspace/your_files/Lao-Hac/` theo tên `*thumb*/*bia*/*cover*`: **0 file thumbnail/ảnh bìa**. Chỉ có gợi ý chữ trong brief A6, chưa chốt và chưa dựng: ngang mặt lão Hạc lớn + cậu Vàng + "SUẤT CƠM CỦA CẬU VÀNG?" (bản v2) / "BÁN CẬU VÀNG RỒI KHÓC?" (bản v1); dọc lão ôm cậu Vàng + "CẬU VÀNG ƠI...".
- Cần tạo riêng **thumbnail ngang 1920×1080 (tối thiểu 1280×720) JPG/PNG + bìa dọc 1080×1920**, đúng nhân vật, mặt lớn, 1 dòng tò mò, owner chốt dòng chữ trước khi dựng — agent 2 không tự chốt thay.

## 6. Điểm chặn final (lý do FAIL) + bàn giao agent 3/10

1. **Thiếu thumbnail ngang + bìa dọc** (mục 5) — chặn đóng gói/đăng, không chặn ghép test.
2. **`canh-doc-64/canh-35-doc-1080x1920.jpg` chữ giả thư pháp cháy trong tranh** — sửa/tạo lại trước final dọc.
3. **Show meme ngang mới 1280×720** — render lại 1920×1080 từ 18 meme gốc trước final ngang (bản dọc đã đạt 1080×1920).
4. Cảnh báo nguồn ghép: chỉ dùng `SC*.jpg` (ngang), `canh-*-doc-1080x1920.jpg` (dọc), `inset/raw/*.jpg`, badge PNG, show phép thuật; **loại** contact sheet, bảng inset, thẻ `hinh-doc-1080x1920/*`, file `media-generation-*`, show quay-bar/preview.
5. Check chéo agent 1 khớp: 64 cảnh + show sau 27 = 65 khối hình; meme/badge chỉ nửa đầu (≤27/≤13), 0 từ cảnh 45; inset IN11 gói kín chỉ hàm ý khớp thay thế nhạy cảm.

**Kết luận: FAIL cho gói final, PASS cho ghép test ngang/dọc** với 3 điểm chặn trên. Agent 3/10 tiếp tục được trên bộ cảnh/inset/meme hiện có; final chỉ chốt khi thumbnail có + cảnh dọc 35 sạch chữ + show ngang 1920×1080.
