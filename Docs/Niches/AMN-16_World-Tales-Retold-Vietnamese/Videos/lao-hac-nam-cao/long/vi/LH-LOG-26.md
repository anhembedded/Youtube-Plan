# LH-LOG-26 — Nhật ký gen giọng LH-MP3-26 (2026-12-27)

> Mã số: **LH-LOG-26** (khuôn `LH-<LOẠI>-<SỐ>` theo LH-MA-25, cùng đợt 26). Kịch bản nguồn: LH-SCRIPT-26 cảnh 01–08, VO-001 đến VO-039. Trạng thái: **chờ owner nghe duyệt; chưa QC tai người độc lập.**

- **Gen mới 39/39 segment, tái dùng 0 segment.** Không chép/đổi tên LH-MP3-24 (MD5 khác nhau). Thoại cảnh 01–08 nguyên văn mẫu LH-SCRIPT-24 đã duyệt, nhưng giọng được gen lại toàn bộ từ text của LH-SCRIPT-26.
- Bảng giọng LH-17: ông giáo người dẫn GM-1230 Nguyễn Ngọc Ngạn AI (ref-GM1230-7s.wav, tempo 1.00, giữ y nguyên chất); Lão Hạc 224 Đào Tấn Thành (tempo 0.95); Binh Tư 245 Minh Hào (tempo 1.05); vợ ông giáo 128 Liên Hương (tempo 1.02); người bán cá **nam** 229 Khôi Nguyên (tempo 1.10, gain +0,8 dB, tươi tỉnh chợ sớm, lão gọi “chú”); học trò bé trai 238 Kiều Linh (tempo 1.03).
- Pipeline: VieNeu int8 clone từ ref LH-17, normalize từng dòng, lặng 0,35s giữa các VO, nối raw `LH-MP3-26-raw.wav`, loudnorm 1 pass, xuất MP3 192 kbps.
- Segment: `segments-LH-MP3-26-20261227/` (39 file WAV, đặt tên theo VO/cảnh/giọng). Manifest từng dòng (VO, cảnh, giọng, tempo, gain, duration, thẻ diễn, text): `LH-MP3-26-manifest.txt`.
- Đo thật bằng ffprobe/ffmpeg loudnorm: **duration 379,65 giây (6:19,7)**, size 9.112.941 byte, **−16,16 LUFS tích hợp, true peak −1,93 dB, LRA 2,60**. Raw trước loudnorm: 379,65 giây.
- Chưa QC tai người độc lập: chưa kiểm chứng bằng tai người về phát âm, luyến láy, tách-tạch chỗ nối và cảm xúc từng dòng; chờ owner nghe duyệt trước khi gen giọng toàn tập.
