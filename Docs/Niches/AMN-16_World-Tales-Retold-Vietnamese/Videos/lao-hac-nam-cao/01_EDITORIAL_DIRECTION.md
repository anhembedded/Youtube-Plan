# LÃO HẠC — Bố cục chuẩn không che nội dung (v3, owner chốt hướng 2026-12-22)

Nguyên tắc: **mỗi vùng một việc, không vùng nào lấn vùng nào.** Ảnh không bao giờ
lọt dưới phụ đề; phụ đề không bao giờ xuống đáy; inset không bao giờ che mặt;
nội dung quan trọng không bao giờ nằm dưới UI của nền tảng.

## 1. Bản ngang 1280×720 (final 1920×1080, nhân 1,5)
| Vùng | Tọa độ y | Việc |
|---|---|---|
| Header | 0–52 | Tên tập góc trái, nhỏ |
| Phụ đề | 60–164 | Tối đa 2 dòng, karaoke màu theo người nói, nền tối riêng của band |
| Đường kẻ vàng | 168 | Ranh giới cứng band / ảnh |
| Ảnh (card bo góc) | 176–680, x 40–1240 | Nhân vật/bối cảnh, mặt ở nửa trên card |
| Đáy trống | 680–720 | Né thanh tiến trình YouTube, không chữ, không mặt |
- Inset/badge meme: pill góc **dưới-phải trong card**, cách mép 14px (1x),
  chỉ khi thêm thông tin; mặt nhân vật luôn ở nửa trên card nên không bị che.
- Zoom chậm tối đa 3,2% toàn khung (đoạn bi 2,2%) — lề card ≥40px nên zoom
  không đẩy nội dung ra khỏi safe zone.

## 2. Bản dọc 720×1280 (final 1080×1920, nhân 1,5) — thiết kế lại, không cắt từ ngang
| Vùng | Tọa độ | Việc |
|---|---|---|
| Header | y 24–84 | Tên tập |
| Phụ đề | y 92–252, lề phải 118 | Tối đa 2 dòng, né cột nút phải TikTok |
| Ảnh (card) | y 264–1008, x 36–612 | Mặt ở nửa trên, x ≤612 né rail tim/bình luận |
| Đáy trống | y 1020–1280 | Né caption + thanh UI TikTok/Facebook, tuyệt đối không chữ/mặt |
- Inset/badge: pill góc **dưới-trái trong card** (phải là rail UI).
- Crop dọc chọn riêng từng cảnh (mặt cậu Vàng cận ở dọc, toàn thân ở ngang),
  không dùng chung crop ngang.

## 3. Quy tắc chống che (áp mọi cảnh, mọi tập)
1. Mặt người nói nằm trong nửa trên card ảnh; inset/badge chỉ ở góc dưới card.
2. Phụ đề tối đa 2 dòng/cụm; cụm dài thì chia cụm theo nhịp giọng, không thu
   nhỏ chữ, không tràn xuống ảnh.
3. Không chữ nào ở đáy khung (cả ngang lẫn dọc).
4. Crop neo chỉ lấy 1 nhân vật, kiểm mép crop không lộ panel nhân vật trùng.
5. QC bố cục: trích khung đầu/giữa/cao trào/cuối cả 2 hướng, đối chiếu tọa độ
   vùng ở trên; lấn vùng = fail, sửa crop/cụm chữ rồi render lại đoạn đó.
6. Sơ đồ vùng: `bo-cuc-safe-zone-ngang.jpg`, `bo-cuc-safe-zone-doc.jpg`.

## 4. Hài meme GenZ mạnh hơn (v3, nửa đầu)
- Hook test v3: "Check var luôn nè… CẬU bốn chân… vibe chủ tịch không cần họp!"
- Badge inset meme trên hình: VIBE CHỦ TỊCH / SUẤT CỦA CẬU VÀNG /
  0 ĐỒNG • 100% ĐÁNG YÊU — meme nhìn thấy được, không chỉ nghe.
- Meme chỉ ở lời dẫn ông giáo + badge; thoại nhân vật giữ tiếng làng quê;
  đoạn bi cắt hẳn badge + meme (dòng 4–5 test v3 không badge).
- Bổ sung kho meme cho script: xem `04-meme-genz-bo-sung-v3.md`.

## 5. Trải nghiệm người xem

Đối chiếu [AX-1 đến AX-8 của kênh](../../Channel/Editorial-and-Trust.md) với [kịch bản tiếng Việt](long/vi/05_SCRIPT.md) và [trạng thái sản xuất](TRACKING.md).

| Nguyên tắc | Áp dụng cho tập | Kiểm trước khi đăng |
| :--- | :--- | :--- |
| AX-1 | Mở bằng nghịch lý Lão Hạc bán chó rồi khóc như mất người thân. | Kiểm tiếng và hình từ khung đầu. |
| AX-2 | Ông giáo tự trào ở nửa đầu. Lời thoại giữ chất làng quê. | Nghe duyệt mẫu giọng và kiểm chỗ chuyển từ hài sang trầm. |
| AX-3 | Câu đùa của Ông giáo gắn với cử chỉ hoặc inset. | Xem thử xem câu đùa có hiểu được từ tình huống đang diễn ra. |
| AX-4 | Giảm hài từ cảnh 33 và cắt từ cảnh 45. | Nghe điểm chuyển, đoạn cao trào và khoảng lặng cuối. |
| AX-5 | Phụ đề ở dải trên và hình kể đúng nhịp câu. Bản dọc có crop riêng. | So khung với lời và kiểm vùng an toàn ở cả hai khổ. |
| AX-6 | Giữ cách xưng hô làng quê và cách gọi Cậu Vàng của kịch bản. | Nghe tên riêng, xưng hô và đối chiếu chữ trên màn hình. |
| AX-7 | Hành động dành dụm và lời dặn của Lão Hạc trả lời nghịch lý mở đầu. | Xem liền mạch đoạn bán chó, gửi tiền và đoạn kết. |
| AX-8 | Kết bằng câu hỏi về Lão Hạc. Ghi công Nam Cao và nguồn chuyển thể. | Đối chiếu câu hỏi trong kịch bản, mô tả và thẻ cuối. |

## 6. Điều người xem nhận ra

| Mục | Nội dung |
| :--- | :--- |
| Insight | Qua những việc nhỏ Lão Hạc làm cho con và Cậu Vàng, người xem nhận ra cách ông giữ tình thương và phẩm giá khi lựa chọn ngày càng ít đi. |

## 7. Truy vết mục tiêu

Đối chiếu [Clarify](../../../../Project-Management/Initiation-phase/Clarify/Clarify.md). [Hồ sơ theo dõi tập](TRACKING.md) ghi những phần đã có bằng chứng.

| ID | Phạm vi của tập và bằng chứng cần có |
| :--- | :--- |
| O5 | Dùng kết quả xem và giữ chân của loạt kiểm chứng. Tập dài này chưa có dữ liệu xuất bản. |
| O1 | Theo dõi tình trạng kiếm tiền ở cấp kênh trong YouTube Studio. |
| O2 | Ghi giờ, chi phí, các lượt sửa giọng và bố cục khi hoàn tất tập. |
| O3 | Đối chiếu khổ ngang và dọc bằng mẫu đã xem và kết quả sau khi đăng. |
| O4 | Dùng câu hỏi cuối và nhận xét người xem để kiểm điều họ rút ra từ lựa chọn của Lão Hạc. |
| AC6 | Đọc kết quả theo loạt video kiểm chứng trước khi kết luận về ngách. |
| AC1 | Xác nhận bằng trạng thái Partner Program của kênh. |
| AC3 | Đối chiếu nhật ký sản xuất và chi phí với hạn mức khi đã hoàn tất tập. |
| AC4 | Dùng nhật ký quyết định của dự án cho các lựa chọn nền tảng, ngôn ngữ, định dạng và công cụ. |
| AC5 | Owner kiểm câu hỏi kết và mối liên hệ với hành động trong truyện trước khi duyệt đăng. |
