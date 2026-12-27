# LH-DIFF-18 — Tóm tắt thay đổi LH-SCRIPT-18 so bản cũ (2026-12-27)

Bản cũ: `01-KICH-BAN-LAO-HAC-BAN-DAI-CUON.md` (94 cảnh, 715 dòng, 7.158 tiếng, một giọng miles).
Bản mới: `LH-SCRIPT-18-LAO-HAC-SAN-KHAU-NHAN-VAT-PHU-20261227.md` (94 cảnh, 744 dòng, 7.622 tiếng, ~43,8 phút ước lượng @2,9 tiếng/giây).
Diff đầy đủ từng dòng: `LH-DIFF-18.patch`.

## Thay đổi khung
- Giữ nguyên 94 cảnh, không thêm cảnh dư; +29 dòng thoại/dẫn, +464 tiếng (~+2,6 phút), vẫn trong khung 40–60 phút.
- Thêm đầu file: bảng khóa giọng LH-17 (6 vai khóa), 3 vai chờ cast mẫu (hàng xóm, người mua, người gạ vườn), con trai + cô gái không thoại nên không cast.
- Thêm bản đồ sân khấu 7 nhân vật phụ + 30 dòng chỉ dẫn `[SÂN KHẤU ...]` tại cảnh (không đọc TTS).
- Cảnh 01–02 thay bằng đoạn đầu giật gân/hài 27/12: Binh Tư đập cổng báo tin dữ → quay ngược "chó thôi mà" → giới thiệu Lão Hạc của Nam Cao sớm. Callback cảnh 83–84 là chính buổi sáng mở đầu.
- Credits cảnh 94: bỏ một giọng miles, ghi dàn giọng LH-17 + vai chờ cast.

## Sân khấu từng nhân vật phụ (mới/sửa)
| Nhân vật | Trước | LH-SCRIPT-18 |
|---|---|---|
| Người bán cá LH-NV-08 | 08, 59 rời nhau | Vòng 08 gói lá chuối "hai miệng ăn" → 46 bữa cá cuối người bán trêu "ăn sang" → 59 gói thêm không ai ăn |
| Học trò LH-NV-09 | Trẻ con chung chung 07/43/60/66/91 | Một đứa hay hỏi xuyên suốt, giọng 238; thêm 76 ngừng đọc nhìn bóng lão; 91 thuộc bài thật, đảo nghĩa "cậu thuộc bài" 07 |
| Người mua chó LH-NV-10 | Chỉ 49–50, dễ thành ác nhân | Thêm 45 ghé cổng hứa sân rộng, ăn no; 49 lời hứa quay lại làm lão đau; không ác, chỉ bình thường |
| Người gạ vườn LH-NV-11 | Chỉ 36 | Vòng 20 nghe bàn tán, hỏi mấy sào → 35 lẫn đoàn thăm bệnh gợi bán → 36 trả giá cao hơn, đóng cổng → 89 đi qua không gạ nữa |
| Cô gái LH-NV-12 | 12 hiện hình mờ | 12 hành động gói khăn bên bếp, không thoại/tên/số phận; 22 callback trong tưởng tượng cưới vợ của lão |
| Hàng xóm LH-NV-07 | Rải rác 17/19/20/33/35/83/85 | Vòng dư luận làng: nhờ trông nhà → kêu/khen → bàn tán → mang thuốc, thăm khoai rau → 73 nhờ viết thư → 83 cổng đóng → 85 người bàn tán quét sân lặng lẽ |
| Con trai LH-NV-06 | Nhắc nhiều, chưa gọi là sân khấu | Gọi rõ nhân vật vắng mặt là động cơ: 04 phải phép → 11–12 cổng trống, đám cưới hụt → 16 kể chuyện đêm trăng → 22 tưởng tượng ngày về → 36 chỗ quay về → 70 giấy vườn → 73 thư bặt → 80 vườn nguyên → 89–90 chờ, lá thư |

## Nhạy cảm / hài
- Quét danh sách tự tử/giết/máu/bả chó/thuốc độc/xác chết/thi thể/treo cổ/dao đâm/quẩy/nhảy bar/trộm = **0**.
- Hai chỗ đoạn đầu mẫu 52 VO đổi sang hàm ý để quét 0: "cụ Hạc chết rồi" → "cụ Hạc không còn nữa rồi"; "xin bả chó" → "xin gói bột đắng". **Chờ owner duyệt**; giữ nguyên văn mẫu cần ngoại lệ rõ.
- "Trộm vặt" cảnh 18 → "lấy vặt"; "bắt cậu" cảnh 50 → "đưa cậu đi"; thẻ `[deadpan]` → `[tỉnh bơ]`.
- Hài tình huống nửa đầu, giảm sau bán cậu cảnh 50; beat thêm sau 50 đều trầm; từ cảnh 78 không hài/meme/badge vui (4 chữ "cười" còn lại là bi/meta: không cười nữa, chuyện cười ngày ấy, đã cười lão, câu hỏi khán giả).

## Chưa làm / chờ duyệt
- Chưa gen giọng/hình toàn tập. 3 vai chờ cast cần mẫu giọng owner duyệt trước khi gen.
- Neo đã đủ 12/12 theo LH-NEO-00 cập nhật 27/12 — kịch bản duyệt xong cần khớp neo với góc sân khấu mới: người mua cảnh 45, người gạ vườn 20/35/89, người bán cá 46, cô gái/con trai tưởng tượng 22.
- Ước lượng thời lượng chưa phải duration đo thật.

## QC độc lập LH-QC-18
- PASS nội dung để owner duyệt, chưa đủ điều kiện gen giọng toàn tập (3 vai chờ cast). 5 lỗi nhỏ QC nêu đã sửa trong LH-SCRIPT-18: chủ ngữ gói cá cảnh 46, "Đứa hay hỏi hỏi" cảnh 43/66, lặp "Viết xong" cảnh 73, ghi rõ 238 đọc mọi thoại trẻ con + một giọng đại diện đọc mọi thoại người làng, số thống kê sân khấu 30 dòng và tiếng bản cũ 7.158. Chi tiết: `LH-QC-18-DOC-LAP-20261227.md`.
