# Checklist đoạn thử Lão Hạc 2D màu nước 30 giây v2
- [x] Làm lại theo kiểu TikTok @cuocsmm đã xem: 2D màu nước cận mặt, mắt/miệng biểu cảm lớn, nền làng mờ, cắt thẳng theo lượt thoại; không copy hình/âm thanh/nội dung gốc
- [x] Hình cận mặt mới 1920×1080: Ông giáo, Lão Hạc, Cậu Vàng; không dùng nhân vật vector phẳng bản cũ
- [x] Chuyển động limited animation bằng code PIL/FFmpeg, không dùng chế độ video/hạn mức video tuần, không render 3D: nghiêng/gật đầu nhẹ, chớp mắt ~3,4 giây/lần, tay/chân trước cử động nhẹ, zoom đẩy chậm
- [x] Nhép miệng: vùng miệng Ông giáo (người nói) dao động theo biên độ giọng thật từng khung hình; Cậu Vàng miệng/tay phản ứng nhẹ
- [x] Cắt 6 shot theo thoại 0–30 giây đầu MP3 Lão Hạc 15 phút; phụ đề vàng nền tối vùng trên, đủ dấu, tự co chữ bản dọc không tràn mép
- [x] Ngang 1280×720, 30,00 giây, 30fps, H.264 High/yuv420p, AAC, 20.039.824 byte, decode scan đạt
- [x] Dọc 720×1280, 30,00 giây, 30fps, H.264 High/yuv420p, AAC, 13.029.534 byte, decode scan đạt
- [x] QC trực quan khung 2/8/14/24 giây ngang + dọc: mặt lớn rõ, phụ đề đọc được, không cụt chủ thể chính
- [ ] Chưa QC nghe tai người; chuyển động là limited animation từ ảnh tĩnh (không phải hoạt hình vẽ từng khung), chờ owner duyệt phong cách trước khi nhân toàn tập
