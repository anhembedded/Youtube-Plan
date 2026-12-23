# Rà Lão Hạc theo skill repo + sửa inset + QC độc lập (2026-12-23, chưa đăng)

Đã đọc: `~/workspace/custom-skills/narrated_story_video_production/SKILL.md` + `references/qc-and-packaging.md`, timeline.json, checklist inset, script v3, build-test.py, build-doc-full-man-hinh.py. Kiểm khung thật qc-inset-hien-tai.jpg + ffprobe các bản.

## Kết luận thẳng: user đúng — video chưa bám hết skill

## Bảng lỗi (fault table)

| # | Lỗi theo skill | Bằng chứng đo/khung | Mức | Trạng thái |
|---|---|---|---|---|
| 1 | Inset nhỏ/thưa nên người xem tưởng không có: ngang 340/1280px (26%), chỉ 17 lượt inset + 6 badge / 931s, lượt đầu ở ~63,7s (sau intro) | build-test.py inset_w=340; timeline overlay_count=23 | Cao | ĐÃ SỬA mẫu: preview full-frame inset 480/1280 (37,5%) + viền vàng + fade; final phải áp toàn tập |
| 2 | Badge đè inset bản dọc full (cùng góc dưới-trái, badge phủ đáy inset SC05) | qc-inset-hien-tai.jpg khung dưới-trái; build-doc overlay_geom cùng x=36,y đáy 1500 cho cả hai | Cao | Mẫu ngang badge đối diện inset; bản dọc final phải tách góc (badge trên inset hoặc góc phải né rail) |
| 3 | Ngang là card + pillar blur + band, không full-frame (skill: full frame, no pillars/contact sheet) | build-test.py make_canvas; khung ngang qc-inset | Cao | Mẫu sửa full-frame 1920×1080; toàn tập ngang chưa render lại |
| 4 | Chưa final: ngang/trơn 1280×720 FFmpeg, chưa vidkit 1920×1080; show meme ngang 720p | ffprobe 1280×720 High/yuv420p; timeline blockers | Cao | Chờ duyệt giọng mới render final 1 lần từ source |
| 5 | Giọng toàn tập vẫn bản cũ phẳng; thẻ cảm xúc chưa vào TTS toàn tập, v4 chưa duyệt/chưa áp; chưa QC tai người | Mẫu v2/v3/v4; user chê không cảm xúc/luyến láy | Cao | Chặn final — chờ owner chốt v4 + độ dài |
| 6 | Karaoke ước lượng tỉ lệ, không word-onset đo thật; intro/Short/JA không karaoke (JA 0 thẻ \k) | ASS ngang 3386 \k nhưng header ghi ước lượng; ban-nhat/phu-de-Nhat.ass 0 | Trung | Ghi rõ giới hạn, không gọi đạt chuẩn |
| 7 | Hình giữ lâu: 65 block/145 dòng, median 10,9s, dài nhất SC50 32,7s, SC47 32,4s, SC55 31,5s — nguy cơ buồn ngủ | timeline.json đo | Trung | Final cân nhắc thêm hình/inset cảnh dài, không kéo giãn |
| 8 | Credits SC64 nền trống, chưa thẻ 2 cột + tên giọng tổng hợp thật + khai AI trên khung credits | timeline blockers | Trung | Chưa đóng gói/đăng được |
| 9 | Canh dọc 35 có chữ giả thư pháp cháy trong tranh | timeline blockers | Trung | Sửa/thay hình trước final dọc |
| 10 | File Nhật test lỗi moov (đang render dở/hỏng), chưa kiểm chứng được; JA dùng cùng timeline/inset, badge VI bỏ — nguy cơ clone/dùng lại | ffprobe moov atom not found; render_ja.py | Cao | Không giao JA cho tới khi file hoàn chỉnh + QC + bản Việt song song |
| 11 | Nhạc nền toàn tập chưa có trong bản có giọng (chỉ show + bản trơn có nhạc); loudness bản trơn −14 LUFS đạt, bản giọng chưa đo lại sau intro | timeline blockers | Trung | Đo mix 10–15% ở final |
| 12 | Inset đúng dòng thoại + vẽ riêng + badge cắt từ cảnh 45: ĐẠT | timeline 17 inset IN01–IN13, badge_scenes_ge_45=[] | — | Giữ |
| 13 | Phụ đề vùng trên, màu theo người nói (6 style), header, không đáy: ĐẠT về vị trí/màu | ASS styles + khung QC | — | Giữ; karaoke timing xem #6 |
| 14 | Dọc full 1080×1920 hình riêng 64/64, né rail/caption: ĐẠT bố cục, trừ badge đè inset #2 | ffprobe + qc-doc-full | — | Sửa #2 khi render lại |
| 15 | Hook giây đầu + giới thiệu sau intro + câu hỏi khán giả cảnh 63 + meme cắt từ 45: ĐẠT cấu trúc | script v3 + preview hook | — | Giữ |
| 16 | Chưa đăng, thumbnail/gói đăng có, link bản dài để trống: ĐẠT cổng duyệt | goi-dang/ | — | Giữ chưa đăng |

## Đã sửa trong lượt này
- [x] Preview inset rõ full-frame ngang 1280×720 test (final 1920×1080 inset ~720px), inset 480px viền vàng fade-in, badge không đè, 2 đoạn IN01/IN02 đúng dòng thoại, audio gốc v3
- [ ] Áp chuẩn inset lớn + full-frame cho toàn tập ngang/dọc — chỉ làm khi owner duyệt mẫu + chốt giọng (tránh render final 2 lần)
- [x] QC độc lập trên preview sửa: vòng1 FAIL (chồng phụ đề/band/lệch A-V) → sửa → vòng2 PASS (1280×720 High/yuv420p, 9,900s, decode 0) (checker riêng, không phải người dựng)

## Cổng chặn final (không tự vượt)
1. Owner duyệt mẫu giọng v4 + chọn cắt chữ ~15:30 hay giữ ~20 phút.
2. Render final vidkit/1920×1080 ngang + dọc sửa badge/inset, credits 2 cột, thay canh-doc-35, nhạc nền mix, QC độc lập ≥2 vòng trên file final.
3. JA: file hoàn chỉnh, localisation đo được, kèm tiếng Việt song song, chưa QC bản ngữ.

## QC độc lập vòng 1 (checker riêng) + sửa
- QC FAIL vòng 1: phụ đề chồng dòng t=5s, band đen đỉnh 19,4%, lệch A/V 0,403s, docstring/script lệch file thật.
- Đã sửa: ASS đúng cửa sổ 2 đoạn (không dòng thừa, timestamp 0–9,85s), bỏ band đen, video 9,900s/audio 9,897s, script burn phụ đề + docstring khớp 1280×720/inset 480/2 đoạn, decode đạt. Chờ QC vòng 2 trên file đã sửa.
