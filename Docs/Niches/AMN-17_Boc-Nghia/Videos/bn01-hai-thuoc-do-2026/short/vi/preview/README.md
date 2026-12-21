# Mẫu podcast có minh họa và thoại — BN-01
<!-- LAYOUT: SECTIONS -->

## Xem bản thử

Bản thử đã rút khỏi quy trình làm BN-01 theo SRC-684. File nằm đây như lịch sử kỹ thuật. [Kịch bản Tầng 5](../../../long/vi/05_SCRIPT.md) là hồ sơ đang làm.

- [BN-01 · MP4 43,875 giây](BN-01-podcast-illustrated-voice-test.mp4), dọc 900 × 1600, 24 fps. AAC mono 48 kHz, giọng tổng hợp tiếng Việt Microsoft An.
- **Cấu trúc:** lời dẫn mở → lời kể VOV với cảnh người qua đường → lời kể trong nghiên cứu Singapore với cảnh trò chuyện → phản ví dụ Tân Lộc với cảnh trước cửa nhà → câu hỏi cuối. Hình đổi theo ý thoại, có phụ đề đốt vào khung và dòng nguồn trong các đoạn dẫn.
- **Trạng thái:** bản thử cục bộ chưa được owner duyệt. Thời lượng này thuộc đoạn thử, không đặt thời lượng cho tập đầy đủ. Lời của đoạn thử được ráp từ các mệnh đề trong [sổ Tầng 2](../../../02_SOURCE_DOSSIER.md) và câu hỏi biên tập, không phải bản thoại Tầng 5 đã khóa.

## Bộ hình

- **VA-01 · Trò chuyện ở bàn nhà:** [PNG](VA-01_podcast-ai-test.png). Gợi cuộc đối thoại về lựa chọn gia đình. Dùng với F-02/F-03.
- **VA-02 · Phản ứng cộng đồng:** [PNG](VA-02_podcast-ai-test.png). Gợi chuyện bị bàn tán qua hình người đi ngang và ô thoại trống. Dùng với F-01. Không dựng lại cảnh đánh.
- **VA-03 · Góc nhìn người cha:** [PNG](VA-03_podcast-ai-test.png). Biểu tượng ngưỡng cửa và phong bì minh họa lời kể, dùng với F-04/F-05. Không mô phỏng căn nhà, diện mạo hay địa điểm thực.
- Ba ảnh do ImageGen tích hợp tạo từ mô tả gốc, không dùng ảnh tham chiếu bên thứ ba hoặc nhân vật có thật. Bản gốc 941 × 1672 px mỗi ảnh. Cả ba dùng đúng tỷ lệ xấp xỉ 9:16, vừa khung mẫu 900 × 1600 mà không phóng qua kích thước nguồn. Khi thiết kế bản 1080 × 1920, có thể đặt hình trong khung có khoảng thở hoặc tạo ảnh đủ kích thước cho khung toàn màn hình.
- Trạng thái nội bộ: **CLEARED WITH CONDITIONS** cho mẫu đã duyệt phạm vi tạo, giữ nhãn *Minh họa AI* và vai trò minh họa. Kiểm lại chính sách, phương án tỷ lệ và quyền đối với bất kỳ tài sản mới nào trước khi phát hành. Không có ảnh gốc từ các bài báo hoặc nghiên cứu trong clip.

## Kiểm bản xuất

- Kiểm trực quan khung ở khoảng 2, 9, 20, 34 và 41 giây. Phụ đề trong khung, dấu tiếng Việt hiển thị, các đoạn lời kể có tên nguồn và nhãn minh họa xuyên suốt.
- Giải mã toàn bộ qua FFmpeg kết thúc không lỗi. Âm lượng tích hợp đo được khoảng −16,54 LUFS, true peak −1,35 dBTP. Tệp 3.078.163 byte, SHA-256 `2ef7fd9210b741d4c2b4e355283c65d57d9e0ef18f8cf079230a5c1687a70b2c`.
- Chưa đo hiệu quả khán giả, chất lượng trên điện thoại thật hoặc phản ứng khi nền tảng xét duyệt. Giọng Windows dùng để thử nhịp, chưa là lựa chọn giọng của tập.

## Prompt đã chạy

### VA-01

```text
Vertical 9:16 still image for an illustrated Vietnamese spoken podcast, first of a matching sequence of three story illustrations. Scene: eye-level, two adult Vietnam-coded people in everyday contemporary clothing at a simple kitchen table, side profile or away from the camera so their faces remain entirely anonymous, a plain unopened envelope resting on the shared table. One speaker makes a small open-palmed explanatory gesture, the other listens, natural quiet conversation. Show a candid domestic exchange about helping family, without implying blame or romance. Original 2D editorial ink-and-gouache picture-book artwork for adult readers, contemporary magazine illustration, thick graphite contours, visible coarse paper grain, restrained ochre rust, muted deep teal, ink-black and warm paper cream, evenly weighted light. Medium shot, 9:16 crop-safe focusing in the middle 60% of the frame, keep bottom quarter quiet for optional subtitles. Visibly illustrative and stylized, no realistic people or locations, no text, no words, no digits, no logos, no captions, no watermark, no border, no cash exchange, no sexual suggestions. Never a real scene reproduction.
```

### VA-02

```text
Vertical 9:16 still image for an illustrated Vietnamese spoken podcast, second of a matching sequence of three story illustrations. Scene: at a Vietnamese neighborhood courtyard, a generic anonymous adult woman figure with a simple grocery bag passes in foreground while a pair of adult audience figures stand at a distance. Two very simple wisps of blank speech-shaped ink hover above the distant group as restrained visual metaphor for a rumor, not visibly accusing anyone. No threatening poses, no depiction of violence, no occupation markers, no sexual references. Original 2D editorial ink-and-gouache magazine illustration for adults, thick graphite contours, visible coarse paper grain, restrained ochre rust, muted deep teal, ink-black and warm paper cream, evenly weighted light. Medium wide shot, 9:16 crop-safe, focus middle 60%, bottom quarter visually quiet for subtitles. Anonymous small or averted faces, stylized, no real-life reproduction, no text, no lettering, no logos, no border, no watermark.
```

### VA-03

```text
Vertical 9:16 still image for an illustrated Vietnamese spoken podcast, third of a matching sequence of three story illustrations. Scene: same modest Vietnamese courtyard visual language, a single older adult seen from behind pauses at a half-open wooden door, holding one plain cream envelope. Two shadows of passersby fall on the ground in opposite directions, a subtle visual metaphor for differing judgments about the same family over time. Plausible depth and light, calm body language, no blame. Original 2D editorial ink-and-gouache magazine illustration for adult readers, graphite contours, visible coarse paper grain, restrained ochre rust, muted deep teal, ink-black and warm paper cream, evenly weighted light. Unlike a poster, capture a concrete frozen narrative moment, medium shot with crop-safe framing middle 60%, bottom quarter quiet for subtitles. Stylized anonymous figures, fictional illustration, no identifiable place, no text or letters, no money, no logos, no border, no watermark.
```
