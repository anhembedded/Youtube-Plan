# Checklist video dọc FULL màn hình — Lão Hạc (chưa đăng)

Yêu cầu owner 2026-12-23: full màn hình luôn, nội dung né các điểm cần thiết (UI TikTok).

- [x] 1080×1920 tràn khung: hình cảnh dọc riêng 64/64 full-frame, bỏ card safe-zone + nền mờ của bản test v3 720×1280
- [x] Zoom chậm một chiều + crossfade 0,3s giữa cảnh, show meme Cậu Vàng dọc full-frame sau cảnh 27
- [x] Cấu trúc giữ nguyên: hook cảnh 01 → giới thiệu Nam Cao 1943 (hình minh họa crop dọc giữ nhà văn + đèn dầu) → cảnh 02–64
- [x] Né UI trên: header y≈172, phụ đề karaoke vùng trên từ y≈244 (dưới thanh tab/tìm kiếm TikTok), dải tối mờ trên cùng để đọc chữ, không che mặt nhân vật
- [x] Né rail phải: phụ đề MarginR 205 (chữ kết thúc trước x≈875), inset/badge đặt bên trái
- [x] Né caption dưới: inset/badge đáy ở y=1500, vùng caption/progress TikTok (~1560–1920) để trống nội dung quan trọng
- [x] Phụ đề màu theo người nói + karaoke, đủ dấu, khóa timing giọng cũ; inset/badge khóa đúng dòng thoại
- [x] Audio giữ nguyên bản dọc v3 (giọng cũ + intro + nhạc show), chưa QC nghe tai người
- [ ] Owner duyệt bố cục full màn hình trước khi đăng; giọng toàn tập vẫn bản cũ (chờ chốt mẫu v4)
- [ ] Chưa đăng, chưa push Drive/GitHub bản này

File: `Lao-Hac-doc-full-man-hinh-1080x1920.mp4` · preview `preview-doc-full-man-hinh-75s.mp4` · QC `qc-doc-full-man-hinh-preview.jpg`
Script dựng: `build-doc-full-man-hinh.py` · phụ đề `phu-de-doc-full-1080.ass`
