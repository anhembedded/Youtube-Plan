# LH-VI-DOC-151 — Nhạc ấm quê bớt buồn, test 5p SC01–07

Ngày: 2026-12-28. Owner phán nhạc LH-VI-MP3-149 "âm thanh buồn quá" → làm lại **LH-VI-MP3-151**, trộn vào video **LH-VI-150** (hình UI147 giữ nguyên từ 148). Chưa đăng, chưa push, chờ owner nghe duyệt.

## Lỗi gốc bản 149 gây buồn
- Pad trầm + gảy ngũ cung Rê thưa, nhịp lê, nhiều khoảng trống.
- Dip gần tắt 22–36s (0,35) và 177–188s (0,30) làm đoạn đầu/giữa nặng như nhạc tang.

## Bản 151 sửa gì
- Tông **Sol trưởng ngũ cung** sáng, nhịp **96 bpm** quê nhẹ, câu giai điệu đi lên, luyến láy duyên.
- Nhạc cụ tự tạo thuật toán/AI nguyên gốc: dây gảy kiểu đàn tranh, sáo tre mềm, pad ấm cao (không drone trầm), bass gốc–quãng năm đi lên, mõ gỗ + shaker rất nhẹ đoạn hài. Không sample, không giai điệu có bản quyền; khai báo nguồn gốc thuật toán khi phát hành/đăng ký.
- Hài duyên đầu: SC02 nắng sân, SC03 hai bát cơm nhịp nhảy nhẹ, SC05 vợ chồng; SC07 lớp học sáng, kết Sol trưởng ấm.
- Chỉ **chùng nhẹ** đoạn bi ngắn: gói bột đắng 22–36s gain 0,50; "phần còn lại của con mình" 177–188,5s gain 0,55; câu đinh "hết cứu rồi" 84–90s duck 0,72. Không gần tắt nữa.
- Toàn tập nguyên tắc giữ: hài giảm sau SC50, cắt nhạc hài/SFX vui từ SC78, bi cuối thưa rồi lặng (áp khi dựng toàn tập, test này SC01–07).

## Mix vào LH-VI-150
- Giọng LH-MP3-26 giữ nguyên, nhạc volume 0,50 + sidechain duck theo giọng (threshold 0,015, ratio 5, attack 18ms, release 380ms) — nhạc chìm dưới giọng, không tranh thoại.
- Toàn file loudnorm ~−14 LUFS (đo ngang −14,1 LUFS, true peak −1,8 dBFS).
- Nhạc riêng đo −21,9 LUFS, peak −6,2 dBFS, 307,40s.
- Hình stream-copy nguyên vẹn từ 148 (streamhash video ngang/dọc trùng 148), chỉ thay audio.

## File
- LH-VI-MP3-151-NHAC-NEN-AM-QUE-TEST-5P.mp3 (+ .wav gốc trộn)
- LH-VI-MP3-151-MAU-45S-NHAC-AM-QUE.mp3 (mẫu nghe nhanh)
- LH-VI-VIDEO-150-TEST-5P-SC01-07-NGANG.mp4 / -DOC.mp4
- LH-VI-DOC-151-NHAC-CUES.json, LH-VI-QC-150-CHECKLIST.md
