# Opening animatic — ghi chú sản xuất

Bản animatic 34.565 s trên timeline, file render 34.621 s. Vidkit đọc 23 clip với 0 lỗi. File preview có video 854×480, audio và phụ đề tiếng Anh.

- 0.000–2.000 s · Phố. Thẻ tạm.
- 2.000–5.900 s · Thử đồ. Trang giữ vị trí các panel đã hiện và thêm ô tiếp theo tại 3.200 và 4.400 s. Đã kiểm bố cục trong khung render. Ba trạng thái dùng hình khối tạm để thử bố cục, chưa có diễn xuất thật.
- 5.900–10.100 s · Phụ kiện. Thẻ tạm.
- 10.100–13.600 s · Gag nước hoa. Nhạc rút tại 11.400 s và trở lại tại 12.400 s. Chưa có tiếng xịt, tiếng cười và room tone. Khoảng lặng đo được 11.6–12.4 s.
- 13.600–16.600 s · Hero pose. Thẻ tạm.
- 16.800–19.348 s · Gemma xem giờ. Cắt sang khung điện thoại và bắt đầu ping cùng lúc tại 19.448 s. Cue ngắn 0.480 s, kết thúc tại 19.928 s trước khi take “Huh? A text?” bắt đầu tại 19.948 s.
- 21.886 s · Bàn phím dẫn vào cảnh Cap trước hình 0.200 s. Take Cap 22.586–29.362 s. Đổi khung ở 26.506 s, trong vùng dưới ngưỡng âm tái kiểm theo mốc take trong audio design. Cần kiểm điểm rơi theo từ bằng tai khi hoàn thiện mix.
- 30.162–33.765 s · Gemma trả lời. Giữ hết cảnh đến 34.565 s. Vidkit báo vùng lặng 33.6–34.5 s bao gồm đuôi take và phần giữ hình. Tổng mix đo được −14.6 LUFS, peak báo cáo −1.3 dB. Đây là bản phối thử, chưa nghiệm thu nghe.

## Đầu vào cho 043B

- [Sáu prompt để Owner gen](image-prompts.md) và các ảnh canon. Chờ hình phố, ra khỏi phòng tắm, trang thử đồ, trang phụ kiện, trang nước hoa và hero. Thử crop đồng hồ và điện thoại từ master sẵn có trước khi yêu cầu thêm ảnh.
- Cần Foley cho cửa, móc áo, vải, phụ kiện và nước hoa, tiếng cười phù hợp giọng Gemma, ambience, và nhạc có nhịp phù hợp opening. Bản nháp dùng nhạc acoustic có sẵn.
- Chuỗi ba trạng thái tích lũy đã thực hiện được bằng bố cục tĩnh và cut. Chưa có thiếu hụt Vidkit được xác nhận cần spec phát triển. Khi có tranh, kiểm điểm đặt watch inset và hiệu ứng ping trên khung thật.
- Preview cục bộ nằm tại `long/en/produce/VP-026_opening-directors-cut/build/pilot01-opening-directors-cut_preview.mkv` trong thư mục video.


## Bản ráp với artwork Owner · 2026-12-06

- Owner giao sáu ảnh nguồn 1672×941. Lưu nguyên bản trong `assets/images/opening/`. Bản dựng dùng cả sáu ảnh, mở lần lượt ba ô thử đồ, cắt bốn cận cảnh phụ kiện và giữ phản ứng nước hoa trước khi mở ô Gemma cười.
- Timeline dài 35.465 s, 33 clip, 0 lỗi. Mốc đổi nhịp là phố 0.000, cửa phòng tắm 2.000, montage thử đồ 2.900, phụ kiện 6.800, hai nhịp xịt 11.070 và khoảng 11.540, ngắt nhạc 12.300–13.300, hero 14.500, xem giờ 17.500, ping 20.348, Cap 22.986, Gemma đáp 31.062 s. Tiếng xịt là Foley tổng hợp từ hai nhịp nhiễu lọc.
- Kiểm contact sheet toàn đoạn cho thấy tranh đã lên đủ. Ngôi sao đã xuất hiện từ cảnh khăn quấn tóc và kính đã xuất hiện trong trang thử đồ. Xử lý hai insert phụ kiện trong bản ráp như cử chỉ chỉnh lại. Insert 5:55 PM đang là chữ trên master. Trang phụ kiện cung cấp một khung dây túi, nên bản ráp giữ một cận cảnh tháo dây.
- Vidkit xuất MKV 1080p/30 với thoại và phụ đề EN. Kiểm MKV báo −16.3 LUFS và −0.6 dBTP, ngoài ngưỡng mục tiêu. MP4 xem thử dùng cùng hình, cân lại âm và đo trên chính file xuất được −14.3 LUFS, true peak −2.5 dBTP, 35.500 s. SHA-256 `b861b96bb8502a2870af0d65cbfa6d325c832ad6e43df6eb384f73515acf1b8f`.
- MP4 cục bộ nằm tại `long/en/produce/VP-026_opening-directors-cut/build/pilot01-opening-owner-cut.mp4` trong thư mục video. Còn kiểm nghe bằng tai, hoàn thiện ambience và Foley phụ kiện/cười nếu có nguồn phù hợp, và đưa cân âm của MP4 về đường xuất chính.

## Nhịp chậm hơn, thêm Foley và hai khung thoại

- Timeline sửa dài 42.815 s với 39 clip và 0 lỗi. Cho khán giả thêm thời gian ở phố, ba ô thử đồ, bốn cận cảnh phụ kiện và hero. Giữ phản ứng gag trong 1.3 s, giữ khoảng trước câu đáp Gemma 1.15 s tính từ đuôi take Cap.
- Giữ Cap riêng khi thấy laptop. Khi Cap chuyển sang đề nghị dời lịch, dùng hai khung Gemma trái và Cap phải từ 34.156 đến 37.312 s. Sau đó trở về Gemma toàn khung để đọc phản ứng trước lời đáp.
- Thêm Foley tạm từ kho dùng chung. Vải ở cú bỏ đồ và dây túi, tap nhẹ ở kính, sao và son, chime nhỏ ở hero. Giữ tiếng chân, ping, bàn phím và hai nhịp xịt đã có. Cần thay tiếng xịt tổng hợp bằng hai take độc lập để đặt chính xác theo từng panel.
- [Prompt ElevenLabs](elevenlabs-opening-prompts.md) có ba take Jessica và mười cue Foley/ambience thật. Không có ba take giọng Jessica mới trong file xem thử hiện tại. Sau khi có âm, chốt nhịp từng câu trước khi khóa mix.
- MP4 xem thử nằm tại `long/en/produce/VP-026_opening-directors-cut/build/pilot01-opening-slower-split.mp4` trong thư mục video.

## Foley ElevenLabs Owner giao · 2026-12-06

- Đã gắn đủ mười take Owner giao gồm phố, cửa, móc áo, vải đáp, kính, sao má, son, dây túi và hai nhịp xịt. Tên file và nguồn gốc được ghi ở asset register. Hai lần xịt có clip độc lập, căn bằng điểm lên tiếng đo gần 0.10 và 0.34 s trong hai nguồn. Điểm lên tiếng theo timeline xấp xỉ 15.82 và 16.65 s.
- Giữ đoạn ngắt nhạc 17.45–18.75 s. Giữ bố cục điện thoại hai khung và giọng Gemma/Cap đã dùng trước trong tập.
- Ba take thoại mới có nhãn ElevenLabs **Mark – Casual, Relaxed and Light**. Chưa đặt các take này vào lời tự nói của Gemma vì hồ sơ giọng tập dùng **Jessica – Playful, Bright, Warm**. [Ba take cần gen lại](elevenlabs-opening-prompts.md#giọng-gemma--text-to-dialogue)
- MP4 theo nhịp chậm có Foley mới nằm tại `long/en/produce/VP-026_opening-directors-cut/build/pilot01-opening-elevenlabs-foley.mp4` trong thư mục video.

## Ba take Gemma đã được Owner xác nhận · 2026-12-06

- Owner xác nhận ba file là giọng Gemma, nhãn Mark ở tên tải xuống bị sai. Lưu các bản sao y nguyên theo tên `OPEN_GEMMA_01_weekend.mp3`, `OPEN_GEMMA_02_thats_me.mp3` và `OPEN_GEMMA_03_perfume_laugh.mp3`. Ánh xạ theo thứ tự giờ tạo 15:59:44, 16:00:01 và 16:00:40.
- Đặt take vào 3.250–6.097 s, 7.990–10.341 s và 19.390–22.786 s. Lời đầu nối qua ô thử đồ đầu tiên. Giữ ô chọn được bộ đồ và ô bật cười lâu hơn để cuối câu vẫn nằm trên đúng hành động. Timeline 45.385 s, 46 clip, 0 lỗi.
- MP4 xem thử nằm tại `long/en/produce/VP-026_opening-directors-cut/build/pilot01-opening-gemma-foley.mp4` trong thư mục video. Cần rà bằng tai nội dung, âm sắc và phụ đề với take, cùng cách nghe Foley qua loa điện thoại.

## A/B chuyển động

Đã dựng năm clip A/B có audio, bản B toàn đoạn và bản 854×480. [Audit, chỉ đạo shot và file duyệt](motion-direction.md). Chờ Owner duyệt hướng trước khi dùng cho phần còn lại.
