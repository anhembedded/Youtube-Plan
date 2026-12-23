# Checklist hook + giới thiệu tác phẩm ghép toàn tập Lão Hạc v3 (2026-12-23)

- [x] Cấu trúc theo owner: hook thu hút cảnh 01 trước (0–12,033s, cắt đúng keyframe/mốc cảnh 02 trong timing.json), giới thiệu tác phẩm sau intro (12,033–28,133s), rồi cảnh 02 vào truyện; không thẻ tiêu đề im lặng.
- [x] Kịch bản giới thiệu viết lại có câu nối từ hook ("Câu chuyện ấy chính là Lão Hạc…") và câu nối vào cảnh 02 ("Qua lời ông giáo…" → "Tôi là ông giáo làng…"): `00-Kich-ban-hook-gioi-thieu-tac-pham.md`.
- [x] Chi tiết có nguồn: đăng báo lần đầu 1943 (VnDoc), hiện thực phê phán/người nông dân giữ nhân phẩm (NXB Văn học), ngôi kể ông giáo (VnDoc); không năm sinh tranh cãi, không spoil, quét nhạy cảm 0.
- [x] Hình minh họa mỹ thuật mới `gioi-thieu-nam-cao/minh-hoa-nha-van-1940-lao-hac.jpg` (2048×1152, tranh tự vẽ gợi tác giả, không ảnh thật nên không vướng quyền ảnh tư liệu; khai AI ở mô tả/credits khi đăng) full-frame, zoom chậm 6%, fade 0,3s, nhãn pill "LÃO HẠC — Nam Cao • 1943" không đè mặt (QC khung `qc-hook-gioi-thieu.jpg`).
- [x] Giọng khóa Ông giáo VO-001, 3 dòng đo thật 4,555/4,565/5,779s, phụ đề vùng trên nền tối đủ dấu khóa theo timing dòng, chuẩn hóa −18 LUFS/dòng + nâng khớp −14 LUFS toàn tập.
- [x] Ghép toàn tập không nén lại phần cũ: stream-copy hook + đoạn giới thiệu + phần còn lại v2 (show meme Cậu Vàng mới giữ nguyên, chỉ lùi 16,1s); bản v3 931,58s (15:31,58), 1280×720 test, 30fps, H.264 High/yuv420p, AAC 48kHz stereo, SHA-256 `51811da21c002c5c133d633f2f1a2e78ab7a2ee4f6bd2fe05520258786581ba5`; đoạn giới thiệu đo −13,94 LUFS khớp toàn tập.
- [x] Decode scan toàn file v3 đạt, không cảnh báo timestamp sau khi cắt hook đúng 361 khung; QC trực quan khung hook/giới thiệu/cảnh 02 đạt.
- [x] Preview 50s đầu (hook + giới thiệu + đầu cảnh 02) xuất riêng để owner duyệt nhanh.
- [ ] Chưa QC nghe tai người; đây là test 720p FFmpeg, chưa vidkit final 1920×1080, chưa bản dọc tương ứng, chưa thumbnail/gói đăng, chưa đăng — chờ owner duyệt cấu trúc mở đầu này.
