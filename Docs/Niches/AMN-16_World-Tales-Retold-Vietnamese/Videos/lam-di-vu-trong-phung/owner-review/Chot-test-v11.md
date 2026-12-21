# Làm Đĩ — Chốt test v11 (kế thừa v10 đã duyệt)

- **Ngày chốt:** 2026-12-21 (Asia/Saigon)
- **Tác phẩm:** “Làm Đĩ” — Vũ Trọng Phụng
- **Kênh:** Thế Giới Truyện Cổ Tích (@truyencotichTGioi), series văn học Việt riêng trong kênh
- **Trạng thái:** chủ kênh duyệt test v10; v11 chỉ thêm thời gian giữ phả hệ hoàn chỉnh trước khi push bản chốt. Chưa đăng, chưa phải final toàn tập.

## Khung kể đã khóa

- Huyền là nhân vật trung tâm; Quý chỉ là khung gặp lại/người chứng.
- Người dẫn là “tôi”, bạn của Quý, không có tên trong truyện nên không tự đặt tên; kể lại từ cuốn vở của Huyền.
- Intro gây tò mò, chưa lộ nguyên nhân/kết cục; tên tác giả Vũ Trọng Phụng ở mở đầu và thẻ cuối.
- Người kể, Huyền, Quý, cha, mẹ cả, vợ bé và anh trai dùng đúng neo mỹ thuật; không bịa nhân vật khi đã có neo.
- Inset chỉ dùng khi bổ sung thông tin hình chính chưa có; không lặp chi tiết đã rõ trong hình chính (ví dụ không inset áo dài trắng khi Huyền đang mặc áo dài trắng).
- Inset gia đình hướng 2 đã chốt: cha ở trung tâm, vợ cả/vợ bé hai bên, Huyền và anh trai ở nhánh dưới; nhánh con chỉ hạ từ nút cha + vợ cả, vợ bé không có line xuống Huyền/anh trai.
- Phả hệ hiện tuần tự theo onset giọng: vợ cả → cha → vợ bé → Huyền → anh trai. Hình không đi nhanh hơn giọng.
- **v11:** sau khi phả hệ hoàn chỉnh, giữ thêm **2,5 giây** (sơ đồ đầy đủ hiện từ khoảng 24,26s đến 27,43s, tổng khoảng 3,17 giây) để người xem xem hết trước khi chuyển cảnh.

## Giọng đã chốt ở v10, giữ nguyên ở v11

- Cảm xúc và luyến láy đạt yêu cầu chủ kênh; thẻ biểu cảm phải thực sự đi vào TTS.
- Từ “ai” chỉ người đọc đúng tiếng Việt, hiển thị “Ai ĐẨY CÔ XUỐNG DỐC?”, không đọc/hiển thị như “AI” trí tuệ nhân tạo.
- Giọng người dẫn nhanh tự nhiên, bỏ khoảng lặng thừa gây cảm giác chậm/lag.
- Bỏ vibrato/độ rung sai ngữ cảnh ở giọng người dẫn; giữ nhấn từ khóa, cao độ và luyến láy tự nhiên đúng chất bi kịch châm biếm.
- Mẹ dùng giọng riêng, không trùng giọng Huyền; âm lượng từng dòng được chuẩn hóa, điểm nối sạch click theo đo máy.

## Hai bản test chốt

| Bản | Mục đích | Kích thước | Thời lượng | Dung lượng | SHA-256 |
|---|---|---:|---:|---:|---|
| `Lam-Di-TEST-v11.mp4` | Ngang, YouTube | 1280×720 | 35,47s | 13.647.190 byte | `184681fac144a98c0160e033396d065101fd7077efbd589191a4aecf0f96479a` |
| `Lam-Di-TEST-v11-doc.mp4` | Dọc, TikTok | 720×1280 | 35,47s | 13.641.281 byte | `e421ef87ca0cd65c4c94f55d94280ffd74ab687bf4d36310e5b869748b27e4f3` |

- Bản dọc thiết kế lại nguyên dàn hình từ ảnh gốc, bố cục TikTok riêng, không crop từ bản ngang.
- Cả hai: 30fps, H.264 High/yuv420p, AAC 48kHz stereo, faststart, decode toàn file không lỗi.
- Loudness đo máy: −14,01 LUFS, true peak −3,39 dBTP.
- Lúc chốt test (2026-12-21) media ở Drive thư mục `Lam-Di-Vu-Trong-Phung`; ngày 2026-12-21 đã đưa vào repo hai bản test và bộ hình (D-244); giọng, nhạc, phụ đề rời không có trên Drive.

## Giới hạn nói thẳng

- Đây là test 720p dựng bằng ffmpeg tương đương, **chưa chạy vidkit thật**. Final toàn tập phải 1920×1080 trên vidkit (bản dọc final 1080×1920), theo pipeline đã khóa.
- Chưa QC nghe bằng tai người cho bản v11; phần cảm xúc/luyến láy dựa trên duyệt của chủ kênh ở v10 và giọng v11 giữ nguyên, chỉ chèn khoảng giữ hình/nhạc.
- Chưa nhân toàn tập 64 cảnh và chưa đăng YouTube/TikTok; chờ chủ kênh duyệt bước nhân toàn tập.

## Pipeline áp dụng tiếp

Duyệt script → neo nhân vật/bối cảnh/inset → mẫu giọng ngắn → test khoảng 30 giây ngang + dọc → 6 QC độc lập → nhân toàn tập → final vidkit → đóng gói Drive/source đầy đủ → chủ kênh duyệt mới đăng. Sửa lỗi chỉ sửa đoạn lỗi rồi ghép lại, không làm lại toàn bộ khi không cần.
