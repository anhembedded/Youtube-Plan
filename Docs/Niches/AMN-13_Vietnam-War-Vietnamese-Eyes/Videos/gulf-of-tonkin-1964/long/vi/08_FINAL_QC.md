# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

- **Video:** Gulf of Tonkin Incident 1964 (`gulf-of-tonkin-1964`)
- **Định dạng:** long (Bản dài 16:9, 1920×1080, 30 fps, theo `produce/VP-005_vi/project.json`)
- **Ngôn ngữ:** vi (Tiếng Việt: giọng đọc và phụ đề tiếng Việt)
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Ngày lập:** 2026-11-18; viết lại 2026-11-19
- **Bản dựng được kiểm:** _chưa có_ (ghi đường dẫn và 12 ký tự đầu sha256 khi có; một bản dựng đổi sau khi kiểm là một lượt kiểm mới)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Sign-off)**
- **Kết luận:** ⚪ Chưa kiểm — chưa có file bản dựng để đo

**Quy ước ô trạng thái:** ⚪ chưa kiểm · 🟢 đạt (phải có số đo hoặc khung hình/timecode đã xem ghi ở cột Bằng chứng) · 🟡 đạt có điều kiện (ghi lý do) · 🔴 không đạt. Không ô nào được đặt 🟢 trước khi có bản dựng. **Mức lỗi:** **Chặn** (không qua cổng) · **Nặng** (sửa, hoặc ghi lý do bằng văn bản) · **Nhẹ** (ghi chú).

## 0. Cách dùng và nguồn

- Phép đo kỹ thuật và rubric chung nằm ở `rubric.md` của bước `review-video` (TE, VI, AU, CO, IM, MO, TX, ST, RE, PO). Chạy trọn bộ rubric trên bản dựng; file này **không chép lại** rubric, chỉ thêm các hàng riêng cho bản dài 16:9 của AMN-13 (mã `SB`, `PC`, `PX`, `EX`, `GH`) và ghi kết quả. Rubric hiện viết cho video ngắn 9:16 (ví dụ TE-1 là 1080×1920, TX-6 là vùng an toàn 9:16): với bản dài này, dùng 1920×1080 và các ngưỡng ở dưới thay cho các hàng đó.
- Người kiểm không phải người dựng. Trợ lý không nghe được âm thanh: độ to và đỉnh âm đo bằng máy; tên riêng, giọng điệu và loa điện thoại là việc của Owner hoặc người nghe thử (AU-7, AU-8).
- Bản chuẩn là bản **tiếng Anh** ([D-149](../../../../../../Decisions/D-149_amn13-tonkin-long-english-is-the-baseline.md), thay D-143 ngày 2026-11-20); khi hai bản khác nhau thì bản EN đúng, và bản VI dẫn xuất từ nó. Mốc đối chiếu: [`06_VISUAL_STORYBOARD.md`](../en/06_VISUAL_STORYBOARD.md) (42 shot) và [`05_SCRIPT.md`](../vi/05_SCRIPT.md) (VI). **Trước khi đo, đọc [§4 của storyboard](../en/06_VISUAL_STORYBOARD.md)**: có năm điểm lệch còn mở (tư liệu sai nghĩa ở S10 và S37, nhịp dài, tổng thời lượng 12:45 so với 18:27, tám shot chưa có tư liệu thật, ảnh dùng lặp). SB-4 và PC-1 không đo được cho đến khi mốc thời gian 42 shot được tính lại theo kịch bản VI.
- Các ngưỡng ghi "đề xuất" là giả định (chưa có số đo của kênh), cần Owner chốt hoặc hiệu chỉnh sau khi có dữ liệu giữ chân thật; không viết như sự thật.
- Lỗi tìm thấy sửa ở tầng gây ra nó (kịch bản, storyboard, tư liệu, giọng, dựng), rồi quay lui theo quy tắc reset ở `TRACKING.md` §3; không vá riêng trong clip. Ghi một dòng vào `Results.md` mục "Kiểm bản dựng": phiên bản, sha256, ngày, kết luận, số lỗi.

## 1. Kỹ thuật hình, âm, màu (rubric TE, VI, AU, CO, TX-1 đến TX-5)

| Mục | Quy chuẩn | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| Độ phân giải, tỉ lệ (TE-1) | 1920×1080, 16:9 | | ⚪ |
| FPS (TE-2) | 30 fps không đổi, không rớt khung | | ⚪ |
| Codec, màu, âm (TE-3 đến TE-5) | H.264 High yuv420p, thẻ màu `bt709`, AAC-LC 48 kHz | | ⚪ |
| Thời lượng, dung lượng (TE-6, TE-8) | Theo mốc chốt ở storyboard §4.2 mục 3; ≤ 50 MiB (D-028) hoặc dựng ngoài kho theo quy tắc kho | | ⚪ |
| Lệch âm hình (TE-7) | ≤ 0,1 giây | | ⚪ |
| Độ to tổng thể (AU-1) | −14 LUFS ± 1 | | ⚪ |
| Đỉnh âm thực (AU-2) | ≤ −1 dBTP | | ⚪ |
| Đổi độ to đột ngột giữa cảnh (AU-3) | Không có (khoảng lặng có chủ đích S08, S12, S27, S42 ngoại lệ, ghi rõ) | | ⚪ |
| Khung đen, hình đứng (VI-1, VI-2) | Mọi hit đều được giải thích bằng một shot trong storyboard | | ⚪ |
| Chớp sáng (VI-3) | Không quá ba lần đổi sáng ngược chiều trong một giây (chỉ là sàng lọc) | | ⚪ |
| Giọng đọc bắt đầu (AU-5) | Bắt đầu trong ≤ 0,5 giây (hoặc ghi lý do nếu mở bằng khoảng lặng) | | ⚪ |
| Phụ đề: tốc độ, dòng, thời lượng, đồng bộ, đúng chữ (TX-1 đến TX-5) | Lời trên màn hình bằng lời đọc và kịch bản; dấu và tên riêng đúng | | ⚪ |

## 2. Nhóm A — Đối chiếu storyboard (video có đúng cái đã duyệt không)

| ID | Kiểm cái gì | Cách đo / ngưỡng | Mức | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| SB-1 | Đủ 42 shot, đúng thứ tự, đúng beat B01 đến B27 | Điền bảng §2.1; thiếu hoặc đảo shot là lỗi | Chặn | ⚪ |
| SB-2 | Đúng tư liệu từng shot (ảnh, clip, bản đồ, thẻ FX); không thay âm thầm | So từng khung với cột "Tư liệu nguồn" và `VA-nn`; ghi mọi thay thế | Chặn | ⚪ |
| SB-3 | Mọi "Asset Spec mới" (S04, S14, S18, S25, S29, S39, S40, S41) đã có bản thật và có dòng trong `02_SOURCE_DOSSIER.md (mục Kiểm kê bản quyền)` | Ảnh có bản quyền hoặc chưa rõ giấy phép: dừng, hỏi Owner | Chặn | ⚪ |
| SB-4 | Thời lượng | Đề xuất: mỗi shot lệch ≤ ±1 giây, mỗi beat ≤ ±10%, cả video ≤ ±5% so với bảng §5 của storyboard | Nặng | ⚪ |
| SB-5 | Cỡ cảnh, cú máy, kiểu chuyển cảnh đúng như ghi (cut, dissolve 0,5 giây, fade 1,5 giây) | Xem khung đầu, giữa, cuối mỗi shot | Nhẹ | ⚪ |
| SB-6 | Bốn khoảng lặng (S08, S12, S27, S42) có thật, đúng độ dài, không bị nhạc hay hiệu ứng lấp | Đo mức âm trong khoảng; xem timecode | Nặng | ⚪ |
| SB-7 | Chưa sửa các điểm lệch còn mở ở storyboard §4.2 mà không quyết | Mỗi điểm có quyết định ghi lại, hoặc ghi "chấp nhận lệch" kèm lý do | Chặn | ⚪ |

### 2.1 Bảng đối chiếu 42 shot (điền từ bản dựng; kế hoạch lấy từ bảng §5 của storyboard, theo kịch bản VI)

| Shot | Beat | Kế hoạch (giờ) | Thực tế (giờ) | Lệch (giây) | Đúng tư liệu? | Ghi chú |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| S01 | B01 | 0:00 - 0:21 | | | | |
| S02 | B01 | 0:21 - 0:42 | | | | |
| S03 | B02 | 0:42 - 1:03 | | | | |
| S04 | B02 | 1:03 - 1:25 | | | | |
| S05 | B03 | 1:25 - 1:45 | | | | |
| S06 | B03 | 1:45 - 2:05 | | | | |
| S07 | B04 | 2:05 - 2:25 | | | | |
| S08 | B04 | 2:25 - 2:45 | | | | |
| S09 | B05 | 2:45 - 3:00 | | | | |
| S10 | B05 | 3:00 - 3:15 | | | | |
| S11 | B06 | 3:15 - 3:30 | | | | |
| S12 | B06 | 3:30 - 3:45 | | | | |
| S13 | B07 | 3:45 - 4:00 | | | | |
| S14 | B07 | 4:00 - 4:15 | | | | |
| S15 | B08 | 4:15 - 4:30 | | | | |
| S16 | B08 | 4:30 - 4:45 | | | | |
| S17 | B09 | 4:45 - 5:15 | | | | |
| S18 | B10 | 5:15 - 5:45 | | | | |
| S19 | B11 | 5:45 - 5:56 | | | | |
| S20 | B11 | 5:56 - 6:08 | | | | |
| S21 | B11 | 6:08 - 6:20 | | | | |
| S22 | B12 | 6:20 - 6:37 | | | | |
| S23 | B12 | 6:37 - 6:55 | | | | |
| S24 | B13 | 6:55 - 7:15 | | | | |
| S25 | B13 | 7:15 - 7:35 | | | | |
| S26 | B14 | 7:35 - 7:52 | | | | |
| S27 | B14 | 7:52 - 8:10 | | | | |
| S28 | B15 | 8:10 - 8:45 | | | | |
| S29 | B16 | 8:45 - 9:20 | | | | |
| S30 | B17 | 9:20 - 9:55 | | | | |
| S31 | B18 | 9:55 - 10:30 | | | | |
| S32 | B19 | 10:30 - 11:10 | | | | |
| S33 | B20 | 11:10 - 11:27 | | | | |
| S34 | B20 | 11:27 - 11:45 | | | | |
| S35 | B21 | 11:45 - 12:45 | | | | |
| S36 | B22 | 12:45 - 13:45 | | | | |
| S37 | B23 | 13:45 - 14:45 | | | | |
| S38 | B24 | 14:45 - 15:15 | | | | |
| S39 | B24 | 15:15 - 15:45 | | | | |
| S40 | B25 | 15:45 - 16:35 | | | | |
| S41 | B26 | 16:35 - 17:30 | | | | |
| S42 | B27 | 17:30 - 18:27 | | | | |

## 3. Nhóm B — Nhịp dựng và sức giữ người xem (PC)

Rubric MO-7 yêu cầu "có điều mới mỗi 15 đến 20 giây" (mốc của kênh ngắn). Với phim tài liệu dài, đề xuất chặt hơn dưới đây.

| ID | Kiểm cái gì | Cách đo / ngưỡng (đề xuất) | Mức | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| PC-1 | Thay đổi thông tin | Cứ 6 đến 10 giây có một thay đổi người xem thấy: hình mới, chữ mới, vùng zoom mới hoặc lớp đồ họa mới. Chỉ pan hay zoom nền trên một ảnh không tính. Liệt kê mọi đoạn > 12 giây không đổi gì | Nặng (> 15 giây: Chặn nếu không có lý do ở PC-2) | ⚪ |
| PC-2 | Shot dài | Mỗi shot > 15 giây phải có lý do ghi lại (khoảng lặng, cảnh then chốt như S31); nếu không, tách hoặc bổ sung tư liệu | Nặng | ⚪ |
| PC-3 | Biểu đồ nhịp | Vẽ độ dài các shot liên tiếp; không có đoạn dài đều đơn điệu; cao trào (S27 đến S32) nhanh hơn rõ so với đoạn dẫn nhập | Nặng | ⚪ |
| PC-4 | Giữ chân 30 giây đầu | Giây 0 đến 2 có chủ thể thấy được và một câu hỏi hoặc điều lạ (ST-1); giây thứ 5 người lạ biết xem để làm gì | Nặng | ⚪ |
| PC-5 | Chỗ nghỉ | Sau mỗi cụm dày thông tin (ví dụ S29 đến S32: hồ sơ, bản đồ, tài liệu) có một chỗ nghỉ về hình hoặc về nhịp | Nhẹ | ⚪ |
| PC-6 | Giữa video | Điểm 40% đến 70% không bị trũng: người xem vẫn có lý do xem tiếp (ST-2, RE-10) | Nặng | ⚪ |
| PC-7 | Kết thúc | Có dư âm, không hụt hơi, không kéo lê; fade 2,5 giây ở S42 khớp nhạc và lời kết | Nhẹ | ⚪ |

## 4. Nhóm C — Quan hệ hình và lời (rubric IM-1, ST-6, RE-1 đến RE-10, thêm PX)

| ID | Kiểm cái gì | Cách đo / ngưỡng | Mức | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| PX-1 | Hình không máy móc | Mỗi shot có tầng nghĩa độc lập hoặc đối trọng như nguyên tắc 2 của storyboard; ghi shot nào chỉ minh họa trực tiếp | Nhẹ | ⚪ |
| PX-2 | Không hình sai nghĩa | Ảnh tàu phóng lôi chung không được gắn tên tàu cụ thể (339, 336, 333); ảnh minh họa phải rõ là minh họa; ảnh người đúng người. Soát đặc biệt S10, S13, S15, S16, S37 | Chặn | ⚪ |
| PX-3 | Thứ tự hình – lời | Hình xuất hiện trước hoặc cùng lúc với lời nhắc tới, không chậm hơn | Nặng | ⚪ |
| PX-4 | Ảnh dùng lặp | `VA-02`, `VA-11`, `VA-15`, `VA-54`, `VA-05b` lần dùng sau phải đổi vùng cắt hoặc vai trò, nếu không bị coi là lặp (RE-1, RE-10) | Nhẹ | ⚪ |
| PX-5 | Một ý một shot | Shot nhiều lớp (S38: ba tài liệu liền nhau) có đủ thời gian cho từng lớp đọc được (RE-5) | Nặng | ⚪ |
| PX-6 | Hai nguồn mâu thuẫn | Chỗ hai nguồn nói khác nhau (Nhân Dân ghi 4, cựu binh ghi 2) hiện rõ là hai nguồn, không phán xét (RE-3) | Chặn | ⚪ |
| PX-7 | Nguồn hiện đúng lúc | Dòng nguồn (source tag) và chú thích hiện khi dùng tư liệu (IM-6) | Nặng | ⚪ |

## 5. Nhóm D — Chữ và đồ họa trên màn hình (rubric TX-6 đến TX-9, CO-3, IM-8)

| ID | Kiểm cái gì | Cách đo / ngưỡng | Mức | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| EX-1 | Thời gian đọc chữ trên hình | Mỗi thẻ chữ ở lại ≥ 1 giây cộng 0,3 giây mỗi từ (TX-8) | Nặng | ⚪ |
| EX-2 | Cỡ chữ và tương phản | Đọc được trên điện thoại ở 30 đến 40 cm; tương phản ≥ 4,5:1 (CO-3) | Nặng | ⚪ |
| EX-3 | Không chồng lấn, không che | Phụ đề, thẻ nguồn, thẻ đồ họa không chồng nhau; không che mặt người và chi tiết tài liệu then chốt (S27, S31) (IM-5) | Nặng | ⚪ |
| EX-4 | Làm nổi bật đúng chỗ | Highlight và kính lúp (`loupe-inset`) rơi đúng chữ cần đọc, đúng lúc lời nhắc tới (S27, S31) | Nặng | ⚪ |
| EX-5 | Bản đồ nhất quán | Phía bắc ở trên; màu Việt Nam (vàng đất) và Hoa Kỳ (xanh thép) cố định; biên giới đất liền có đủ; địa danh nói trong lời đều có trên bản đồ, đúng chính tả (IM-8) | Chặn | ⚪ |
| EX-6 | Số và đơn vị | Số, ngày, tên không bị tách thành mảnh gây hiểu sai giữa các cue phụ đề (TX-10); khớp `02_SOURCE_DOSSIER.md (§1 đến §6)` | Chặn | ⚪ |

## 6. Nhóm E — Liên tục và thống nhất thị giác (rubric CO-4, MO-1 đến MO-6, RE-9)

| ID | Kiểm cái gì | Cách đo / ngưỡng | Mức | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| EX-7 | Bảng màu Battlefield Bronze | Nhất quán; xen ảnh màu và ảnh đen trắng có chủ đích | Nhẹ | ⚪ |
| EX-8 | Hướng chuyển động | Tàu hai phía giữ hướng màn hình ổn định trong cùng một chuỗi (S09 đến S16), không đổi vô cớ | Nặng | ⚪ |
| EX-9 | Chất lượng ảnh khi phóng | Đo số điểm ảnh nguồn so với khung ra (IM-3); phóng quá 2,5 lần phải xem khung 100%; không vỡ, không mờ | Nặng | ⚪ |
| EX-10 | Chuyển cảnh có động cơ | Dissolve cho thời gian trôi hoặc cảm xúc; cut cho hành động; không dùng ngẫu nhiên (MO-6) | Nhẹ | ⚪ |
| EX-11 | Từ tổng thể vào chi tiết | Cận cảnh luôn đến từ cảnh rộng, không nhảy thẳng (MO-4) | Nhẹ | ⚪ |
| EX-12 | Một thiết bị, một nghĩa | Màu, highlight, thẻ có cùng ý nghĩa xuyên suốt (RE-9) | Nhẹ | ⚪ |

## 7. Nhóm F — Âm thanh gắn với hình (đối chiếu [`06b_AUDIO_DESIGN.md`](../en/06b_AUDIO_DESIGN.md); rubric AU)

| ID | Kiểm cái gì | Cách đo / ngưỡng | Mức | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| GH-1 | Âm đi cùng cú cắt | Tiếng pháo trùng khung hình nổ; ping sonar đúng nhịp S22; ± 1 khung (3 điểm đo mẫu) | Nặng | ⚪ |
| GH-2 | Không át giọng | Nhạc và hiệu ứng không che từ nào, nhất là tên người và con số (AU-6) | Chặn | ⚪ |
| GH-3 | Nhạc chuyển ở ranh giới beat | Không cắt cụt giữa câu; dùng J-cut hoặc L-cut ở chuyển cảnh lớn | Nhẹ | ⚪ |
| GH-4 | Bốn lớp âm thanh có mặt | Giọng, nhạc, hiệu ứng, ambience theo thiết kế; không lớp nào thiếu hoặc thừa | Nặng | ⚪ |

## 8. Nhóm G — Giọng điệu và đạo đức hình ảnh (rubric IM-9, RE-8, PO)

| ID | Kiểm cái gì | Cách đo / ngưỡng | Mức | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| GH-5 | Trang trọng ở cảnh tưởng niệm | S14, S40, S41: nhạc, nhịp, chữ không giật gân | Nặng | ⚪ |
| GH-6 | Hình thương vong và tù binh | Không câu view; ảnh S37 đúng nguồn, đúng danh tính | Chặn | ⚪ |
| GH-7 | Cân bằng hai phía | Thời lượng, hình và giọng điệu dành cho Việt Nam và Hoa Kỳ tương xứng, theo D-091; đếm giây mỗi phía | Nặng | ⚪ |
| GH-8 | Bản quyền và chính sách | Mọi tư liệu có dòng trong `02_SOURCE_DOSSIER.md (mục Kiểm kê bản quyền)`, đúng giấy phép; không dùng tư liệu UCI (D-090); giọng AI có ghi nhãn theo chính sách YouTube (PO-1 đến PO-5) | Chặn | ⚪ |

## 9. Nhóm H — Bài test với người xem (không thay bằng đoán)

Ghi theo timecode, không ghi cảm giác. Người test lượt 3 phải là người chưa biết đề tài và không tham gia làm.

| Lượt | Cách làm | Ghi lại | Kết quả |
| :--- | :--- | :--- | :---: |
| 1. Tắt tiếng | Xem hình thôi, không phụ đề | Mạch kể có hiểu được không; chỗ nào rối (timecode) | ⚪ |
| 2. Chỉ nghe | Nhắm mắt, nghe giọng và âm thanh | Chỗ nào chỉ hiểu nhờ hình (timecode) | ⚪ |
| 3. Người lạ | Một người chưa biết đề tài xem một lần, không ngắt | Sau đó hỏi: nhớ gì, đoạn nào chán, đoạn nào khó hiểu; ghi timecode chỗ họ mất tập trung hoặc tua | ⚪ |
| 4. Điện thoại thật | Loa ngoài, ánh sáng ngoài trời, cầm tay 30 đến 40 cm (TX-7, AU-8) | Phụ đề đọc rõ; giọng rõ không cần mở hết cỡ; chữ không bị giao diện app che | ⚪ |
| 5. Tua nhanh gấp đôi | Xem ở tốc độ 2 lần | Ý chính còn kể được không | ⚪ |

## 10. Điều kiện qua cổng và nghiệm thu của Owner (HG-3)

Trình Owner chỉ khi cả bốn điều sau đúng:

- [ ] Mọi mục **Chặn** ở các bảng trên là 🟢 hoặc đã có quyết định bằng văn bản của Owner.
- [ ] Mọi mục **Nặng** là 🟢, hoặc 🟡 có lý do ghi lại.
- [ ] Bảng 42 shot (§2.1) điền đủ; có biểu đồ nhịp (PC-3) và ghi chú người xem (§9).
- [ ] Đã ghi một dòng "Kiểm bản dựng" trong `Results.md` (phiên bản, sha256, ngày, kết luận, số lỗi) và `Publish-Pack.md` khớp bản dựng.

**Nghiệm thu của Owner (HG-3), chỉ Owner điền:**

- [ ] Phê duyệt bản dựng cuối cùng và gói xuất bản (`publish/Publish-Pack.md`) để đăng công khai.
- **Ý kiến của Owner:**
- **Ngày duyệt:**
