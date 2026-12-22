# LÃO HẠC — Checklist hình dọc 1080×1920 (neo + bối cảnh + inset)

Ngày: 2026-12-22. Thiết kế bố cục dọc riêng từ ảnh gốc đã duyệt, không cắt từ bản ngang,
không cắt mép chủ thể (contain trọn), nền blur cùng tranh lấp card.

## Bố cục safe-zone dọc (final 1080×1920)
- [x] Header y36–126, tên tập + loại hình
- [x] Vùng phụ đề y138–378 để trống cho phụ đề video, lề phải né rail TikTok
- [x] Card ảnh x54–918, y396–1512 (x≤918 né cột nút phải)
- [x] Đáy y1530–1920 trống, không chữ/mặt, né caption + UI TikTok/Facebook
- [x] Nhãn pill dưới hình trong card, không đè mặt/nhân vật/vật phẩm, không line/mũi tên
- [x] Ảnh gốc contain trọn, không cắt đầu/mặt/vật phẩm, không mảnh ô kề

## Số lượng
- [x] Neo nhân vật: 7/7 (Lão Hạc, Cậu Vàng, Ông giáo, Vợ ông giáo, Binh Tư, Con trai, Hàng xóm)
- [x] Neo bối cảnh: 25/25 (BG01–BG25, phủ 64/64 cảnh)
- [x] Inset: 13/13 (SC-05, SC-08, SC-21, SC-22, SC-28, SC-32, SC-33, SC-40, SC-42, SC-45, SC-50, SC-59, SC-63)
- [x] Tổng 45 hình, tất cả đúng 1080×1920 JPG

## QC
- [x] Kiểm kích thước máy: 45/45 = 1080×1920
- [x] Xem trực quan mẫu 3 loại: neo Lão Hạc, BG08 đêm đèn dầu, inset SC-63 — nhãn không đè, đáy trống, vùng phụ đề trống
- [ ] Chưa QC nghe tai người (hình tĩnh, không áp dụng)
- [ ] Chờ owner duyệt bộ dọc trước khi nhân toàn tập/dựng video dọc

## Lưu trữ
- Local: `workspace/your_files/Lao-Hac/hinh-doc-1080x1920/` (neo-nhan-vat/ neo-boi-canh/ inset/)
- Script dựng: `build-hinh-doc.py`
- Drive: folder `hinh-doc-1080x1920` trong `Lao-Hac-Nam-Cao` (link trong báo cáo giao)
