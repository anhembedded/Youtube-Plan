# Checklist neo 7 nhân vật Lão Hạc — Nam Cao (2026-12-22)

Chuẩn đã duyệt: canvas gọn, mỗi góc/dáng/biểu cảm/vật phẩm một ô riêng, nhãn pill dưới chân/đáy từng hình, không line/mũi tên, nhãn không đè mặt/nhân vật/vật phẩm, chỉ tạo phần kịch bản thực sự dùng, không tạo bừa/không tạo dư.

- [x] 01 Lão Hạc — 27 ô — 01-lao-hac-mo-rong.jpg (2560×1980)
- [x] 02 Cậu Vàng — 20 ô — 02-cau-vang-mo-rong.jpg (2560×1845)
- [x] 03 Ông giáo — 23 ô — 03-ong-giao-mo-rong.jpg (2560×1952)
- [x] 04 Vợ ông giáo — 14 ô — 04-vo-ong-giao-mo-rong.jpg (2560×1200)
- [x] 05 Binh Tư — 14 ô — 05-binh-tu-mo-rong.jpg (2560×1580)
- [x] 06 Con trai Lão Hạc — 11 ô — 06-con-trai-mo-rong.jpg (2560×1365)
- [x] 07 Hàng xóm — 15 ô — 07-hang-xom-mo-rong.jpg (2560×1720)
- [x] QC trực quan từng hình, sửa mảnh thừa mép crop/chồng nhãn
- [x] Loại vật phẩm/biểu cảm kịch bản không dùng: đòn gánh, chai rượu, lưới cuộn, dao phát cỏ, nón lá, quạt nan, điếu cày/thúng của hàng xóm, ngạc nhiên/cười há miệng của Cậu Vàng
- [x] Không bịa tên con trai, thư từ, kết cục
- [ ] Owner duyệt 6 hình mới (Lão Hạc đã duyệt bố cục)

## QC rà soát cắt mép — vòng 1 (2026-12-22, CHƯA ĐẠT)
- Vòng 1 chỉ thêm lề 18px quanh ô crop và tick đạt — sai: lề không xóa được mảnh ô kề đã lọt vào trong crop. Owner chụp ô Túi tiền (01 Lão Hạc) còn dính mảnh vai hàng biểu cảm phía trên. Các tick vòng 1 bị hủy, không dùng làm bằng chứng.
- Bản trước vòng 2 lưu ở ban-truoc-qc-v2/ (không xóa); bản trước vòng 1 ở ban-truoc-qc-cat-meo/.

## QC rà soát cắt mép — vòng 2 (2026-12-22, sửa đạt thật)
Phương pháp: xem trực quan từng ô của đủ 7 bảng; chỉnh lại tọa độ crop vào khe trống thật giữa các ô nguồn; mảnh ô kề không tránh được bằng crop thì vá bằng gradient màu nền giấy lấy mẫu (qc_clean.py: fill_rects), không vá màu phẳng; đệm 30px nền giấy gradient quanh mỗi ô (pad_smart), không mirror artwork; mép vai ô cận mặt/biểu cảm fade mềm vào nền. Dựng lại, xem lại toàn bộ 7 bảng + zoom hàng vật phẩm, sửa tiếp các vệt còn sót tới khi sạch.

- [x] 01 Lão Hạc: Túi tiền/Bát cơm/Cuốc/Điếu cày/Chõng tre hết mảnh vai/tóc hàng trên; vật phẩm đủ trọn, có lề nền quanh
- [x] 02 Cậu Vàng: Dây dắt hết bậc/mảnh vá mép trên; Ổ rơm đủ đáy; Nằm phơi nắng hết chân chó ô kề hai bên; Gầy mệt hết mảng vá; Nhảy dắt dây/Sủa trông vườn hết mảnh kề
- [x] 03 Ông giáo: Bút lông + nghiên và Bát cháo hết mảnh vai hàng trên (giữ đầu bút/hơi cháo); Ngồi bàn sách đủ bàn; Áy náy/Trầm ngâm hết mảnh góc
- [x] 04 Vợ ông giáo: Kim chỉ + vải vá/Đong gạo chịu/Bếp lửa/Mâm cơm/Đứng bếp đủ trọn, có lề; Cận mặt vai fade mềm, không cắt thẳng
- [x] 05 Binh Tư: Ngồi sụp ôm đầu khóc đủ chân; Nghi ngờ/Ngỡ ngàng/Khóc ân hận/Trầm buồn tóc không chạm mép, hết mảnh góc
- [x] 06 Con trai: Tay nải đủ trọn, có lề
- [x] 07 Hàng xóm: đạt; ô cảnh tụm/xôn xao là khung cảnh chủ ý, không dính mảnh ô kề
- [x] Nhãn pill dưới chân từng ô, không đè nhân vật/vật phẩm/mặt; không line/mũi tên
- [x] Ô cận mặt/biểu cảm cắt vai là chủ ý cận cảnh, mặt/tóc/khăn không bị cắt cụt
- [x] Đã cập nhật 7 hình bản vòng 2 + checklist này lên Drive folder neo-nhan-vat (cập nhật tại chỗ, giữ nguyên link file cũ): https://drive.google.com/drive/folders/1IYAP_U887vFfSX7SyzgPcoaFMytdrkWI
- [ ] Owner duyệt 6 hình mới (02–07) trước khi nhân toàn tập; Lão Hạc đã duyệt bố cục
